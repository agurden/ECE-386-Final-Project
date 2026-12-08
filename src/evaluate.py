"""Run a frozen question set and export evidence for human scoring."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, evaluation setup.
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCORE_FIELDS = ['id', 'category', 'expected_behavior', 'reference_status', 'status',
                'retrieval', 'correctness', 'completeness', 'citations', 'behavior', 'notes']


def load_cases(path, split):
    cases = json.loads(path.read_text(encoding='utf-8'))
    if len({c['id'] for c in cases}) != len(cases):
        raise ValueError('Question IDs must be unique')
    return [c for c in cases if c['split'] == split]


def run_cases(cases, config, top_k, output, answer_fn):
    """Checkpoint each result; preserve failures and evidence, never auto-grade truth."""
    results = []
    for case in cases:
        print(case['id'], case['question'], flush=True)
        try:
            result = answer_fn(case['question'], config, top_k)
        except Exception as exc:
            result = {'status': 'error', 'error': str(exc)}
        results.append({'case': case, 'result': result})
        output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    with output.with_suffix('.csv').open('w', newline='', encoding='utf-8-sig') as handle:
        writer = csv.DictWriter(handle, fieldnames=SCORE_FIELDS)
        writer.writeheader()
        for row in results:
            c = row['case']
            writer.writerow({**{k: c[k] for k in SCORE_FIELDS[:4]}, 'status': row['result']['status']})
    return results


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--split', choices=['development', 'reserved'], default='development')
    parser.add_argument('--list', action='store_true', help='List questions without loading models')
    parser.add_argument('--top-k', type=int, help='Override config retrieval_top_k (default 3)')
    parser.add_argument('--config', type=Path, default=Path('models/gemma3.json'))
    parser.add_argument('--output-dir', type=Path)
    args = parser.parse_args()
    if args.top_k is not None and args.top_k < 1:
        parser.error('--top-k must be positive')
    # Existing answer pipeline resolves data paths relative to the project root.
    import os
    os.chdir(ROOT)
    dataset = ROOT / 'evaluation/questions.json'
    cases = load_cases(dataset, args.split)
    if args.list:
        for case in cases:
            print(case['id'], case['question'])
        return
    config = json.loads(args.config.read_text(encoding='utf-8'))
    top_k = args.top_k if args.top_k is not None else config.get('retrieval_top_k', 3)
    if type(top_k) is not int or top_k < 1:
        parser.error('retrieval_top_k must be a positive integer')
    folder = args.output_dir or Path('results/evaluation') / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    folder.mkdir(parents=True, exist_ok=False)
    metadata = {'created_at': datetime.now(timezone.utc).isoformat(), 'split': args.split,
                'top_k': top_k, 'config': config, 'sha256': {}}
    paths = [dataset, args.config, Path('data/sources.json'), Path('data/processed/chunks.jsonl'),
             Path('data/indexes/embeddings.json'), Path('src/answer.py'), Path('src/retrieve.py'), Path('src/scope.py')]
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, RAG restoration.
    # Ordinary-RAG evaluation does not require the optional rule-engine artifacts.
    if config.get('structured_pilot', False):
        paths.extend([Path('src/structured.py'), Path('src/render_rules.py'),
                      Path('data/structured_pilot_seeds.json'), Path('data/structured/pilot.json')])
    for path in paths:
        metadata['sha256'][str(path)] = digest(path)
    (folder / 'metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    try:
        from .answer import answer_question
    except ImportError:
        from answer import answer_question
    run_cases(cases, config, top_k, folder / 'answers.json', answer_question)
    print('Saved answers, retrieved evidence, metadata, and blank scoring sheet to', folder)


if __name__ == '__main__':
    main()
