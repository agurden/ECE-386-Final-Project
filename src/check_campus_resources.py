"""Inspect retrieval of new public campus resources; not an answer-accuracy test."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, campus resources expansion.
import json
import argparse
from pathlib import Path
try:
    from .retrieve import load_model, check_lengths, fingerprint, select_evidence
except ImportError:
    from retrieve import load_model, check_lengths, fingerprint, select_evidence

CASES = [
    ('How do I schedule a career advising appointment in Handshake?', ['campus-career-advising']),
    ('Where can an undergraduate get help if they are running out of Food Points?', ['campus-life-support','campus-food-security']),
    ('Where can I borrow equipment from the OIT Service Desk?', ['campus-device-checkout']),
    ('How do I reserve a group study room at Duke Libraries?', ['campus-library-spaces']),
    ('How do I submit a non-emergency maintenance request for my dorm?', ['campus-housing-services','campus-housing-contacts']),
    ('Where can I find student organizations on DukeGroups?', ['campus-student-organizations','campus-student-leadership']),
    ('Can I use Duke eduroam when visiting another university?', ['campus-eduroam']),
    ('Where can I track Duke buses in real time?', ['campus-transit']),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate', action='store_true', help='Also save local Gemma development answers')
    args = parser.parse_args()
    import numpy as np
    index_path = Path('data/indexes/embeddings.json')
    index = json.loads(index_path.read_text(encoding='utf-8'))
    if index['chunks_sha256'] != fingerprint('data/processed/chunks.jsonl'):
        raise ValueError('Index is stale')
    model = load_model(index['model'])
    questions = [c[0] for c in CASES]
    check_lengths(model, questions)
    queries = model.encode_query(questions, normalize_embeddings=True, show_progress_bar=False)
    vectors = np.asarray(index['embeddings'])
    rows = []
    for (question, expected), query in zip(CASES, queries):
        evidence = select_evidence(question, index['chunks'], vectors @ query, 3)
        hit = any(p['source_id'] in expected for p in evidence)
        rows.append({'question':question, 'expected_source_ids':expected,
                     'target_source_hit_at_3':hit, 'retrieved_passages':evidence})
        print(('HIT' if hit else 'MISS'), question, flush=True)
    report = {'purpose':'Development target-source routing check, not semantic recall or answer accuracy.',
              'index_sha256':fingerprint(index_path), 'chunks':len(index['chunks']),
              'model':index['model'], 'target_hits':sum(r['target_source_hit_at_3'] for r in rows),
              'questions':rows}
    Path('results/campus_resource_retrieval.json').write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    if args.generate:
        try:
            from .answer import generate
        except ImportError:
            from answer import generate
        config = json.loads(Path('models/gemma3.json').read_text(encoding='utf-8'))
        answers = []
        cases = [(r['question'], r['retrieved_passages']) for r in rows]
        cases.append(('When will the next C1 bus arrive at my stop right now?', rows[-1]['retrieved_passages']))
        for question, evidence in cases:
            try:
                result = generate(question, evidence, config)
            except Exception as exc:
                result = {'status':'error', 'error':str(exc)}
            answers.append({'question':question, 'retrieved_passages':evidence, 'result':result})
            Path('results/campus_resource_answers.json').write_text(json.dumps({'config':config,'note':'Development smoke checks, not held-out accuracy; live-arrival case reuses tracking passages.','cases':answers},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
            print(result['status'], question, flush=True)


if __name__ == '__main__':
    main()
