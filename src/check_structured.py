"""Paired development experiment: change evidence preparation, keep Gemma fixed."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, structured evidence pilot.
import argparse
import json
from pathlib import Path
import time
try:
    from .answer import generate, SYSTEM
    from .retrieve import search
    from .structured import retrieve
    from .evaluate import ROOT, digest
except ImportError:
    from answer import generate, SYSTEM
    from retrieve import search
    from structured import retrieve
    from evaluate import ROOT, digest


def generated(question, passages, config):
    start = time.perf_counter()
    try:
        result = generate(question, passages, config)
    except Exception as exc:
        result = {'status':'error', 'error':str(exc)}
    return {**result, 'question':question, 'retrieved_passages':passages,
            'retrieved_chunks':[p['chunk_id'] for p in passages],
            'generation_only_seconds':round(time.perf_counter() - start, 3)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--reuse-baseline', type=Path, help='Reuse all baseline arms from an earlier paired pilot')
    args = parser.parse_args()
    import os
    os.chdir(ROOT)
    baseline = Path('results/evaluation/retrieval-v4')
    questions = Path('evaluation/structured_pilot_questions.json')
    cases = json.loads(questions.read_text(encoding='utf-8'))
    cached = {}
    if args.reuse_baseline:
        cached = {r['case']['id']:r for r in json.loads((args.reuse_baseline / 'answers.json').read_text(encoding='utf-8'))}
    old = {r['case']['id']:r for r in json.loads((baseline / 'answers.json').read_text(encoding='utf-8'))}
    config = json.loads((baseline / 'metadata.json').read_text(encoding='utf-8'))['config']
    if SYSTEM != Path('models/prompts/baseline.txt').read_text(encoding='utf-8'):
        raise ValueError('Prompt differs from frozen baseline')
    args.output_dir.mkdir(parents=True, exist_ok=False)
    inputs = [questions, baseline / 'answers.json', baseline / 'metadata.json',
              Path('data/structured/pilot.json'), Path('data/structured_pilot_seeds.json'),
              Path('data/processed/chunks.jsonl'), Path('data/indexes/embeddings.json'),
              Path('src/answer.py'), Path('src/retrieve.py'), Path('src/structured.py'), Path(__file__)]
    if args.reuse_baseline:
        inputs.append(args.reuse_baseline / 'answers.json')
    metadata = {'experiment':'structured_source_preparation', 'config':config,
                'sha256':{str(p):digest(p) for p in inputs},
                'scope':'Seven development cases; two historical baseline results reused and labeled. Not held out.'}
    (args.output_dir / 'metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    rows = []
    for case in cases:
        print(case['id'], case['question'], flush=True)
        if cached:
            previous = cached[case['id']]
            if previous['case']['question'] != case['question']:
                raise ValueError('Cached pilot question differs')
            base = {**previous['baseline'], 'evaluation_mode':'reused_pilot_baseline'}
        elif case.get('baseline_id'):
            previous = old[case['baseline_id']]
            if previous['case']['question'] != case['question']:
                raise ValueError('Historical question differs')
            base = {**previous['result'], 'evaluation_mode':'reused_historical_baseline'}
        else:
            passages = search(case['question'], Path('data/processed/chunks.jsonl'), Path('data/indexes/embeddings.json'))
            base = generated(case['question'], passages, config)
        structured = retrieve(case['question'])
        if structured is None:
            raise ValueError('Pilot case did not route')
        result = generated(case['question'], structured, config)
        rows.append({'case':case, 'baseline':base, 'structured':result})
        (args.output_dir / 'answers.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('Baseline:', base['status'], '| structured:', result['status'], flush=True)


if __name__ == '__main__':
    main()
