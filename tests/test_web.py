"""Web transport/session boundaries using synthetic chat, never fake production answers."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, Bluebook web interface.
import unittest
import socket
from unittest.mock import patch

from src.web import create_app, public_result, port_is_listening

CONFIG = {'model':'fixture', 'base_url':'http://127.0.0.1:11434', 'options':{}}


class FakeChat:
    def __init__(self, config):
        self.questions = []

    def ask(self, question):
        self.questions.append(question)
        return {'answer':f'Synthetic reply to turn {len(self.questions)} [1].',
                'status':'answered', 'original_question':question,
                'resolved_question':question, 'rewrite_used':False, 'conversation_seconds':.1,
                'sources':[{'citation':1,'title':'Synthetic source','url':'https://example.duke.edu',
                            'accessed_at':'2026-12-05','text':'Synthetic evidence'}]}


class WebTests(unittest.TestCase):
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, ECE overview and active-server fix.
    def test_existing_local_listener_is_detected_before_startup(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(('127.0.0.1', 0))
            port = listener.getsockname()[1]
            listener.listen()
            self.assertTrue(port_is_listening(port))
        self.assertFalse(port_is_listening(port))

    def setUp(self):
        self.app = create_app(CONFIG, session_factory=FakeChat)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def session(self):
        return self.client.post('/api/sessions').json['session_id']

    def test_questions_use_isolated_sessions_and_preserve_followup_state(self):
        a, b = self.session(), self.session()
        def ask(token):
            return self.client.post('/api/chat', json={'session_id':token,'question':'Follow up'})
        self.assertIn('turn 1', ask(a).json['answer'])
        self.assertIn('turn 2', ask(a).json['answer'])
        self.assertIn('turn 1', ask(b).json['answer'])

    def test_new_conversation_deletes_old_context(self):
        old = self.session()
        self.assertEqual(self.client.delete('/api/sessions/'+old).status_code, 204)
        self.assertEqual(self.client.post('/api/chat',json={'session_id':old,'question':'Hello'}).status_code, 410)
        new = self.session()
        self.assertNotEqual(new, old)

    def test_bad_requests_do_not_reach_chat(self):
        token = self.session()
        for payload in (None, [], {'session_id':token,'question':[]},
                        {'session_id':token,'question':'x'*801},
                        {'session_id':token,'question':'word '*101}):
            with self.subTest(payload=str(payload)[:40]):
                self.assertEqual(self.client.post('/api/chat',json=payload).status_code, 400)
        self.assertEqual(self.app.extensions['bluebook']['sessions'][token]['chat'].questions, [])

    def test_cross_origin_writes_and_foreign_hosts_are_rejected(self):
        self.assertEqual(self.client.post('/api/sessions',headers={'Origin':'https://example.com'}).status_code,403)
        self.assertEqual(self.client.get('/',headers={'Host':'example.com'}).status_code,400)

    def test_concurrent_inference_is_rejected_and_lock_released_after_errors(self):
        token = self.session()
        lock = self.app.extensions['bluebook']['inference_lock']
        lock.acquire()
        try:
            self.assertEqual(self.client.post('/api/chat',json={'session_id':token,'question':'Hello'}).status_code,429)
        finally:
            lock.release()
        entry = self.app.extensions['bluebook']['sessions'][token]
        with self.assertLogs(self.app.logger, level='WARNING'), \
             patch.object(entry['chat'],'ask',side_effect=RuntimeError('Cannot reach local Ollama')):
            response = self.client.post('/api/chat',json={'session_id':token,'question':'Hello'})
        self.assertEqual(response.status_code,503)
        self.assertIn('Open Ollama', response.json['error'])
        self.assertFalse(lock.locked())
        self.assertFalse(entry['busy'])
        self.assertEqual(self.client.post('/api/chat',json={'session_id':token,'question':'Retry'}).status_code,200)

    def test_busy_session_cannot_be_deleted(self):
        token = self.session()
        self.app.extensions['bluebook']['sessions'][token]['busy'] = True
        self.assertEqual(self.client.delete('/api/sessions/'+token).status_code,409)

    def test_expired_sessions_and_capacity_are_bounded(self):
        token = self.session()
        self.app.extensions['bluebook']['sessions'][token]['seen'] -= 4000
        self.assertEqual(self.client.post('/api/chat',json={'session_id':token,'question':'Hello'}).status_code,410)
        with patch('src.web.MAX_SESSIONS',1):
            self.session()
            self.assertEqual(self.client.post('/api/sessions').status_code,429)

    def test_evidence_projection_keeps_citations_text_and_pdf_pages(self):
        result = public_result({'answer':'Synthetic [2].', 'status':'answered',
             'sources':[{'citation':2,'title':'Test','text':'Full relevant paragraph',
                         'pdf_page':4,'evidence_parts':[{'pdf_page':4},{'pdf_page':5}]}],
             'retrieved_passages':[{'text':'Uncited debug record'}]})
        self.assertEqual(result['sources'][0]['pdf_pages'],[4,5])
        self.assertEqual(result['sources'][0]['text'],'Full relevant paragraph')
        self.assertNotIn('retrieved_passages', result)

    def test_page_assets_and_no_store_api_headers(self):
        self.assertEqual(self.client.get('/').status_code,200)
        for path in ('app.css','app.js','icons.svg','favicon.svg'):
            with self.client.get('/static/'+path) as response:
                self.assertEqual(response.status_code,200)
        response = self.client.post('/api/sessions')
        self.assertEqual(response.headers['Cache-Control'],'no-store')
        self.assertIn("script-src 'self'",response.headers['Content-Security-Policy'])


if __name__ == '__main__':
    unittest.main()
