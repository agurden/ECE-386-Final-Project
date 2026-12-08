"""Save fresh conversational development checks; does not automatically grade truth."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, terminal conversation.
import argparse
import hashlib
import json
from pathlib import Path

try:
    from .chat import ChatSession
except ImportError:
    from chat import ChatSession


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path('models/gemma3.json'))
    parser.add_argument('--cases', type=Path, default=Path('evaluation/chat_smoke.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Choose a new output path to preserve previous runs')
    config = json.loads(args.config.read_text(encoding='utf-8'))
    path = args.cases
    cases = json.loads(path.read_text(encoding='utf-8'))
    tracked = [path, args.config, Path('src/chat.py'), Path('src/answer.py'), Path('src/retrieve.py'),
               Path('src/evaluate_chat.py'), Path('src/context_layout.py'), Path('data/sources.json'),
               Path('data/indexes/embeddings.json'),
               Path('data/processed/chunks.jsonl')]
    record = {'note': 'Conversational development smoke checks; source-based review required. Reserved set unused.',
              'config': config, 'sha256': {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in tracked},
              'cases': []}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for case in cases:
        session = ChatSession(config)
        saved = {**case, 'turns': []}
        record['cases'].append(saved)
        for question in case['questions']:
            print(case['id'], question, flush=True)
            try:
                result = session.ask(question)
            except (OSError, ValueError, KeyError, RuntimeError) as exc:
                result = {'original_question': question, 'status': 'error', 'error': str(exc)}
            saved['turns'].append(result)
            args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(f'Saved {sum(len(c["turns"]) for c in record["cases"])} turns to {args.output}')


if __name__ == '__main__':
    main()
