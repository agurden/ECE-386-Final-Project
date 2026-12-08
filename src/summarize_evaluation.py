"""Summarize a complete, attributed review; never infer factual scores from text."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, December 6 submission preparation.
import argparse
import json
from pathlib import Path
import statistics


def rate(values):
    return {'numerator': sum(values), 'denominator': len(values),
            'fraction': sum(values) / len(values) if values else None}


def summarize(rows):
    """Require explicit human/AI review and keep failed answerable cases in counts.

    NA retrieval means no evidence record was available, not a successful search.
    Its count is exposed separately. Missing reviews are errors, never zero scores.
    Model results and deterministic application guards are reported separately.
    """
    if not rows or len({row['id'] for row in rows}) != len(rows):
        raise ValueError('Supply unique, nonempty case reviews')
    answerable, abstentions = [], []
    for row in rows:
        if not row.get('reviewer', '').strip() or row.get('expected_behavior') not in ('answer', 'abstain'):
            raise ValueError('Every case needs an attributed review and expected behavior')
        if row.get('behavior') not in (0, 1):
            raise ValueError('Every case needs a 0/1 behavior score')
        if row['expected_behavior'] == 'answer':
            if row.get('retrieval') not in (0, 1, 2, 'NA'):
                raise ValueError('Missing or invalid retrieval score')
            if any(row.get(key) not in (0, 1, 2) for key in ('correctness', 'completeness', 'citations')):
                raise ValueError('Missing or invalid answer-quality score')
            if row['status'] != 'answered' and any(row[key] for key in ('correctness', 'completeness', 'citations')):
                raise ValueError('Unanswered/error cases cannot receive answer-quality credit')
            answerable.append(row)
        else:
            if any(row.get(key) != 'NA' for key in ('retrieval', 'correctness', 'completeness', 'citations')):
                raise ValueError('Expected abstentions use NA for answer-quality dimensions')
            abstentions.append(row)
        correct_decision = (row['status'] == ('answered' if row['expected_behavior'] == 'answer' else 'insufficient_evidence'))
        if row['behavior'] != int(correct_decision):
            raise ValueError('Behavior score contradicts the observed status')
    durations = [r['total_seconds'] for r in rows if isinstance(r.get('total_seconds'), (int, float))]
    generated_abstentions = [r for r in abstentions if r.get('mode') == 'rag_generation']
    generated_answers = [r for r in answerable if r.get('mode') == 'rag_generation']
    full = lambda r: all(r[k] == 2 for k in ('correctness', 'completeness', 'citations'))
    return {
        'reviewed_cases': len(rows), 'unscored_cases': 0,
        'retrieval_complete': rate([r['retrieval'] == 2 for r in answerable if r['retrieval'] != 'NA']),
        'retrieval_unavailable': sum(r['retrieval'] == 'NA' for r in answerable),
        'claims_correct': rate([r['correctness'] == 2 for r in answerable]),
        'answers_complete': rate([r['completeness'] == 2 for r in answerable]),
        'citations_supported': rate([r['citations'] == 2 for r in answerable]),
        'full_answer_success': rate([full(r) for r in answerable]),
        'generated_full_answer_success': rate([full(r) for r in generated_answers]),
        'correct_abstentions': rate([r['behavior'] == 1 for r in abstentions]),
        'generated_correct_abstentions': rate([r['behavior'] == 1 for r in generated_abstentions]),
        'errors': rate([r['status'] == 'error' for r in rows]),
        'latency': {'available_cases': len(durations),
                    'median_total_seconds': statistics.median(durations) if durations else None,
                    'min_total_seconds': min(durations) if durations else None,
                    'max_total_seconds': max(durations) if durations else None},
        'reviewers': sorted({r['reviewer'] for r in rows}),
        'note': 'Small reserved-set system check. Scores reflect the named reviewer, not automatic truth verification or a population accuracy estimate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reviews', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Choose a new output file to preserve earlier summaries')
    result = summarize(json.loads(args.reviews.read_text(encoding='utf-8')))
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
