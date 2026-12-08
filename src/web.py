"""Serve Bluebook's local web interface using the existing Duke RAG chat backend."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, Bluebook web interface.
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import socket
from threading import Lock
import time
from urllib.error import URLError
from urllib.request import urlopen

from flask import Flask, jsonify, render_template, request

try:
    from .chat import ChatSession, MAX_QUESTION_CHARS
except ImportError:
    from chat import ChatSession, MAX_QUESTION_CHARS

ROOT = Path(__file__).resolve().parents[1]
SESSION_TTL = 60 * 60
MAX_SESSIONS = 32


# AI-generated with OpenAI Codex; see ATTRIBUTION.md, ECE overview and active-server fix.
def port_is_listening(port):
    """Reject a second local server before Windows can reuse its listener port."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.settimeout(.5)
        return probe.connect_ex(('127.0.0.1', port)) == 0


def public_result(result):
    """Send cited evidence to the browser without the full retrieval/debug record."""
    sources = []
    for source in result.get('sources', []):
        visible = {k: source[k] for k in ('citation', 'title', 'url', 'accessed_at', 'text',
                   'cohort', 'scope_note', 'pdf_url', 'pdf_page') if k in source}
        visible['pdf_pages'] = sorted({p['pdf_page'] for p in source.get('evidence_parts', [])
                                       if 'pdf_page' in p} | ({source['pdf_page']} if 'pdf_page' in source else set()))
        sources.append(visible)
    return {k: result.get(k) for k in ('answer', 'status', 'original_question',
            'resolved_question', 'conversation_seconds', 'rewrite_used')} | {'sources': sources}


def create_app(config=None, session_factory=ChatSession):
    config = config or json.loads((ROOT / 'models/gemma3.json').read_text(encoding='utf-8'))
    session_factory(config)  # Validate the selected chat config without loading models.
    app = Flask(__name__, template_folder=str(ROOT / 'web/templates'),
                static_folder=str(ROOT / 'web/static'))
    app.config.update(MAX_CONTENT_LENGTH=8192, TRUSTED_HOSTS=['localhost', '127.0.0.1', '[::1]'])
    # Snapshot the build identity at startup so QA can detect a stale server.
    backend_revision = hashlib.sha256(b'\0'.join(
        (ROOT / 'src' / name).read_bytes()
        for name in ('web.py', 'chat.py', 'answer.py', 'retrieve.py', 'context_layout.py'))).hexdigest()[:12]
    sessions, state_lock, inference_lock = {}, Lock(), Lock()
    app.extensions['bluebook'] = {'sessions': sessions, 'inference_lock': inference_lock}

    def error(message, code):
        return jsonify(error=message), code

    def prune():
        now = time.monotonic()
        for token, entry in list(sessions.items()):
            if not entry['busy'] and now - entry['seen'] > SESSION_TTL:
                del sessions[token]

    @app.before_request
    def same_origin():
        # The server is loopback-only; reject cross-origin browser writes too.
        if request.method in ('POST', 'DELETE'):
            origin = request.headers.get('Origin')
            if origin and origin != request.host_url.rstrip('/'):
                return error('This request must come from the assistant page.', 403)

    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'no-referrer'
        response.headers['Content-Security-Policy'] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; "
            "img-src 'self' data:; connect-src 'self'; base-uri 'none'; "
            "frame-ancestors 'none'; form-action 'self'")
        if request.path.startswith('/api/'):
            response.headers['Cache-Control'] = 'no-store'
        return response

    @app.errorhandler(413)
    def too_large(_):
        return error('That message is too long. Please shorten it and try again.', 413)

    @app.get('/')
    def home():
        return render_template('index.html')

    @app.get('/api/health')
    def health():
        ready = False
        try:
            with urlopen(config['base_url'].rstrip('/') + '/api/tags', timeout=2) as response:
                tags = json.load(response)
            ready = config['model'] in {m.get('name') for m in tags.get('models', [])}
        except (OSError, URLError, ValueError, KeyError):
            pass
        return jsonify(ready=ready, backend_revision=backend_revision, model=config['model'])

    @app.post('/api/sessions')
    def new_session():
        with state_lock:
            prune()
            if len(sessions) >= MAX_SESSIONS:
                return error('Too many open conversations. Close an old conversation and try again.', 429)
            token = secrets.token_urlsafe(24)
            sessions[token] = {'chat': session_factory(config), 'seen': time.monotonic(), 'busy': False}
        return jsonify(session_id=token), 201

    @app.delete('/api/sessions/<token>')
    def delete_session(token):
        with state_lock:
            entry = sessions.get(token)
            if entry and entry['busy']:
                return error('Please wait for the current answer before starting a new conversation.', 409)
            sessions.pop(token, None)
        return '', 204

    @app.post('/api/chat')
    def chat():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return error('Please send a question.', 400)
        question, token = payload.get('question'), payload.get('session_id')
        if (not isinstance(question, str) or not question.strip()
                or len(question) > MAX_QUESTION_CHARS or len(question.split()) > 100):
            return error('Use a question of at most 800 characters and 100 words.', 400)
        if not isinstance(token, str):
            return error('Please start a new conversation.', 400)
        with state_lock:
            prune()
            entry = sessions.get(token)
            if not entry:
                return error('This conversation has expired. Start a new conversation to continue.', 410)
            # Serialize inference: session context and the first resource load stay consistent.
            if not inference_lock.acquire(blocking=False):
                return error('The assistant is finishing another question. Please try again shortly.', 429)
            entry['busy'] = True
        try:
            return jsonify(public_result(entry['chat'].ask(question.strip())))
        except ValueError as exc:
            return error(str(exc), 400)
        except RuntimeError as exc:
            app.logger.warning('Chat request failed: %s', exc)
            if 'Cannot reach local Ollama' in str(exc) or 'could not reach/finish' in str(exc):
                message = 'The local model is unavailable. Open Ollama on this computer, then try again.'
            else:
                message = 'The assistant could not finish a valid cited answer. Try again or rephrase your question.'
            return error(message, 503)
        except (OSError, KeyError):
            app.logger.exception('Saved source/index configuration error')
            return error('The saved sources are not ready. Check the server terminal and setup instructions.', 503)
        finally:
            with state_lock:
                entry['busy'] = False
                entry['seen'] = time.monotonic()
            inference_lock.release()

    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8000)
    parser.add_argument('--config', type=Path, default=ROOT / 'models/gemma3.json')
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding='utf-8'))
        if not 1 <= args.port <= 65535:
            raise ValueError('Choose a port between 1 and 65535')
        if port_is_listening(args.port):
            raise ValueError(f'Port {args.port} is already in use. Stop the existing server before starting another, '
                             'or choose a different --port.')
        app = create_app(config)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    os.chdir(ROOT)  # Existing RAG paths are relative to the project root.
    print(f'Bluebook is ready at http://127.0.0.1:{args.port}')
    app.run(host='127.0.0.1', port=args.port, debug=False, use_reloader=False, threaded=True)


if __name__ == '__main__':
    main()
