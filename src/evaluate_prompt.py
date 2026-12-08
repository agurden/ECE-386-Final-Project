"""Compare a prompt or generator using frozen development evidence."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, answer-instruction experiment.
import argparse
from copy import deepcopy
import json
from pathlib import Path
import time
try:
    from .answer import generate
    from .evaluate import ROOT, digest, run_cases
except ImportError:
    from answer import generate
    from evaluate import ROOT, digest, run_cases


def replay(row, config):
    baseline = row['result']
    if baseline.get('answer_mode') == 'verified_handbook_metadata_lookup' or baseline.get('reason') == 'private_record_unavailable':
        return {**deepcopy(baseline), 'evaluation_mode': 'reused_deterministic_baseline'}
    if 'retrieved_passages' not in baseline:
        raise ValueError('Baseline lacks saved evidence; cannot replay')
    passages = deepcopy(baseline['retrieved_passages'])
    start = time.perf_counter()
    try:
        result = generate(row['case']['question'], passages, config)
    except Exception as exc:
        result = {'status': 'error', 'error': str(exc)}
    return {**result, 'question': row['case']['question'], 'retrieved_passages': passages,
            'retrieved_chunks': baseline.get('retrieved_chunks', []),
            'evaluation_mode': 'frozen_evidence_generation',
            'generation_only_seconds': round(time.perf_counter() - start, 3)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--prompt', type=Path, required=True)
    parser.add_argument('--model', help='Optional generator override; all other inference settings remain fixed')
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    import os
    os.chdir(ROOT)
    rows = json.loads((args.baseline / 'answers.json').read_text(encoding='utf-8'))
    if not rows or any(r['case']['split'] != 'development' for r in rows):
        parser.error('Replay accepts nonempty development runs only')
    questions = [r['case']['question'] for r in rows]
    if len(set(questions)) != len(questions):
        parser.error('Baseline must have unique question text')
    config = json.loads((args.baseline / 'metadata.json').read_text(encoding='utf-8'))['config']
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, generator comparison.
    # Override only the generator name, preserving the baseline inference options.
    if args.model:
        config['model'] = args.model
    config['system_prompt'] = args.prompt.read_text(encoding='utf-8')
    args.output_dir.mkdir(parents=True, exist_ok=False)
    metadata = {'evaluation_mode': 'frozen_development_evidence', 'config': config,
                'baseline': str(args.baseline), 'sha256': {}}
    for path in (args.baseline / 'answers.json', args.baseline / 'metadata.json', args.prompt,
                 Path('src/answer.py'), Path(__file__)):
        metadata['sha256'][str(path)] = digest(path)
    (args.output_dir / 'metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    lookup = dict(zip(questions, rows))
    run_cases([r['case'] for r in rows], config, 3, args.output_dir / 'answers.json',
              lambda q, cfg, k: replay(lookup[q], cfg))


if __name__ == '__main__':
    main()
