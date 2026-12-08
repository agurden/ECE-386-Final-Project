"""Evaluate source rendering separately from previously generated pilot answers."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, deterministic rule rendering.
import argparse
import json
from pathlib import Path
try:
    from .answer import answer_question
    from .evaluate import ROOT, digest
except ImportError:
    from answer import answer_question
    from evaluate import ROOT, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    import os
    os.chdir(ROOT)
    historical = Path('results/evaluation/structured-pilot-final/answers.json')
    previous = json.loads(historical.read_text(encoding='utf-8'))
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, RAG restoration.
    # This archived experiment must never silently replace ordinary-RAG evaluation.
    config_path = Path('models/gemma3-structured.json')
    config = json.loads(config_path.read_text(encoding='utf-8'))
    args.output_dir.mkdir(parents=True, exist_ok=False)
    inputs = [historical, config_path, Path('data/structured/pilot.json'),
              Path('data/structured_pilot_seeds.json'), Path('evaluation/structured_pilot_questions.json'),
              Path('src/answer.py'), Path('src/structured.py'), Path('src/render_rules.py'), Path(__file__)]
    metadata = {'evaluation_mode':'deterministic_source_rendering', 'config':config,
                'note':'Seven existing development questions; historical baseline and structured-RAG arms reused. No new model inference.',
                'sha256':{str(p):digest(p) for p in inputs}}
    (args.output_dir / 'metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    rows = []
    for row in previous:
        case = row['case']
        result = answer_question(case['question'], config)
        if result.get('answer_mode') != 'structured_source_rendering' or result.get('model') is not None:
            raise ValueError('Expected deterministic source rendering, not model generation')
        rows.append({'case':case,
                     'baseline':{**row['baseline'], 'evaluation_mode':'reused_historical_baseline'},
                     'structured_rag':{**row['structured'], 'evaluation_mode':'reused_historical_structured_generation'},
                     'rendered':result})
        (args.output_dir / 'answers.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(case['id'], result['status'], result['answer_completeness'], flush=True)


if __name__ == '__main__':
    main()
