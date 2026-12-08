"""Controlled top-k validation sweep and review-driven configuration selection."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, retrieval tuning.
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import time

try:
    from .answer import generate, build_messages
    from .retrieve import load_model, check_lengths, select_evidence, fingerprint
    from .evaluate import ROOT, digest
except ImportError:
    from answer import generate, build_messages
    from retrieve import load_model, check_lengths, select_evidence, fingerprint
    from evaluate import ROOT, digest

FIELDS = ['id','top_k','expected_behavior','status','correctness','completeness','citations','behavior','reviewer','notes']


def validation_cases(all_cases, plan):
    selected = {c['id']:c for c in all_cases}
    cases = [selected[i] for i in plan['validation_ids']]
    if len({c['id'] for c in cases}) != len(cases) or any(c['split'] != 'development' for c in cases):
        raise ValueError('Tuning accepts unique development cases only; never reserved cases')
    return cases


def run(folder):
    import numpy as np
    plan_path = Path('evaluation/retrieval_tuning_plan.json')
    dataset = Path('evaluation/questions.json')
    plan = json.loads(plan_path.read_text(encoding='utf-8'))
    cases = validation_cases(json.loads(dataset.read_text(encoding='utf-8')), plan)
    cfg_path = Path('models/gemma3-rag.json')
    config = json.loads(cfg_path.read_text(encoding='utf-8'))
    if config.get('structured_pilot'):
        raise ValueError('Tuning requires ordinary RAG')
    index_path = Path('data/indexes/embeddings.json')
    index = json.loads(index_path.read_text(encoding='utf-8'))
    if fingerprint('data/processed/chunks.jsonl') != index['chunks_sha256']:
        raise ValueError('Stale index; rebuild first')
    folder.mkdir(parents=True, exist_ok=False)
    paths = [plan_path, dataset, cfg_path, index_path, Path('data/processed/chunks.jsonl'),
             Path('src/retrieve.py'), Path('src/answer.py'), Path(__file__),
             Path('results/evaluation/retrieval-v4/ai_review.json')]
    metadata = {'experiment':'retrieval_top_k_validation', 'plan':plan,'config':config,
                'sha256':{str(p):digest(p) for p in paths}}
    (folder/'metadata.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
    (folder/'reference_notes.json').write_bytes(paths[-1].read_bytes())
    model = load_model(index['model'])
    questions = [c['question'] for c in cases]
    check_lengths(model, questions)
    queries = model.encode_query(questions,normalize_embeddings=True,show_progress_bar=False)
    vectors = np.asarray(index['embeddings'])
    rows = []
    for offset, (case, query) in enumerate(zip(cases, queries)):
        start = time.perf_counter()
        scores = vectors @ query
        scoring_seconds = time.perf_counter()-start
        values = plan['values'][offset % 3:] + plan['values'][:offset % 3]
        for k in values:
            passages = select_evidence(case['question'],index['chunks'],scores,k)
            messages = build_messages(case['question'],passages)
            message_hash = hashlib.sha256(json.dumps(messages,sort_keys=True).encode()).hexdigest()
            print(case['id'], f'k={k}',f'actual_bundles={len(passages)}',flush=True)
            start = time.perf_counter()
            try:
                result = generate(case['question'],passages,config)
            except Exception as exc:
                result = {'status':'error','error':str(exc)}
            rows.append({'case':case,'top_k':k,'actual_bundles':len(passages),
                         'evidence_words':sum(len(p['text'].split()) for p in passages),
                         'message_sha256':message_hash,'retrieved_passages':passages,
                         'scoring_seconds':scoring_seconds,
                         'request_seconds':round(time.perf_counter()-start,3),'result':result})
            (folder/'answers.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
            print(result['status'],flush=True)
    with (folder/'scores.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        writer=csv.DictWriter(handle,fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({'id':row['case']['id'],'top_k':row['top_k'],
                             'expected_behavior':row['case']['expected_behavior'],'status':row['result']['status']})


def summarize(rows, reviews, plan=None):
    """No subjective grading: require a complete, explicitly attributed review."""
    expected={(r['case']['id'],r['top_k']):r for r in rows}
    if len(expected)!=len(rows):
        raise ValueError('Duplicate experiment rows')
    values = set(plan['values']) if plan else {r['top_k'] for r in rows}
    ids = set(plan['validation_ids']) if plan else {r['case']['id'] for r in rows}
    if len(values) < 3 or set(expected) != {(i,k) for i in ids for k in values}:
        raise ValueError('Incomplete configuration grid; no configuration selected')
    graded={}
    for review in reviews:
        key=(review['id'],int(review['top_k']))
        if key not in expected or key in graded or not review['reviewer'].strip():
            raise ValueError('Unexpected/duplicate/unattributed review')
        row=expected[key]
        behavior=int(review['behavior'])
        if behavior not in (0,1):
            raise ValueError('Behavior must be 0 or 1')
        answerable=row['case']['expected_behavior']=='answer'
        quality=[]
        for field in ('correctness','completeness','citations'):
            if not answerable:
                if review[field]!='NA':
                    raise ValueError('Unanswerable quality fields must be NA')
            else:
                value=int(review[field])
                if value not in (0,1,2):
                    raise ValueError('Quality scores must be 0, 1 or 2')
                quality.append(value)
        if row['result']['status']=='error' and (behavior or any(quality)):
            raise ValueError('Errors cannot receive successful scores')
        if answerable and row['result']['status'] != 'answered' and any(quality):
            raise ValueError('An unanswered answerable case cannot receive answer-quality points')
        if not answerable and row['result']['status'] != 'insufficient_evidence' and behavior:
            raise ValueError('Correct abstention requires insufficient_evidence status')
        graded[key]={'answerable':answerable,'full':quality==[2,2,2],
                     'quality':sum(quality)/6 if answerable else behavior,'behavior':behavior}
    if set(graded)!=set(expected):
        raise ValueError('Review is incomplete; no configuration selected')
    results=[]
    for k in sorted({r['top_k'] for r in rows}):
        subset=[r for r in rows if r['top_k']==k]
        g=[graded[(r['case']['id'],k)] for r in subset]
        positives=[s for s in g if s['answerable']]
        negatives=[s for s in g if not s['answerable']]
        results.append({'top_k':k,'full_answers':sum(s['full'] for s in positives),
                        'answerable_cases':len(positives),'mean_quality':statistics.mean(s['quality'] for s in g),
                        'correct_abstentions':sum(s['behavior'] for s in negatives),'unanswerable_cases':len(negatives),
                        'errors':sum(r['result']['status']=='error' for r in subset),
                        'median_request_seconds':statistics.median(r['request_seconds'] for r in subset),
                        'actual_bundle_counts':[r['actual_bundles'] for r in subset]})
    eligible=[r for r in results if r['correct_abstentions']==r['unanswerable_cases']]
    best=max(eligible,key=lambda r:(r['full_answers']/r['answerable_cases'],r['mean_quality'],-r['errors'],-r['top_k'])) if eligible else None
    return {'configurations':results,'provisional_best_top_k':best['top_k'] if best else None,
            'unique_model_inputs':len({r['message_sha256'] for r in rows}),
            'note':'Review-based validation choice; student reference confirmation and separate final test still required. No default automatically changed.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['run','summarize'])
    parser.add_argument('--run-dir',type=Path,required=True)
    parser.add_argument('--scores',type=Path)
    args=parser.parse_args()
    import os
    os.chdir(ROOT)
    if args.command=='run':
        run(args.run_dir)
    else:
        with (args.scores or args.run_dir/'scores.csv').open(encoding='utf-8-sig',newline='') as handle:
            reviews=list(csv.DictReader(handle))
        metadata=json.loads((args.run_dir/'metadata.json').read_text(encoding='utf-8'))
        result=summarize(json.loads((args.run_dir/'answers.json').read_text(encoding='utf-8')),reviews,metadata['plan'])
        result['scoring_code_sha256']=digest(Path(__file__))
        result['scores_sha256']=digest(args.scores or args.run_dir/'scores.csv')
        (args.run_dir/'summary.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
