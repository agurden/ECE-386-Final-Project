"""Measure two existing preprocessing controls without changing sources or models."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, December 6 submission preparation.
import hashlib
import json
from pathlib import Path

from transformers import AutoTokenizer

try:
    from .collect_resources import extract_main
    from .ingest import build_chunks, fit_token_budget
except ImportError:
    from collect_resources import extract_main
    from ingest import build_chunks, fit_token_budget


def main():
    output = Path('results/preprocessing_impact')
    output.mkdir(exist_ok=False)
    model = 'sentence-transformers/all-MiniLM-L6-v2'
    tokenizer = AutoTokenizer.from_pretrained(model, local_files_only=True)
    naive = build_chunks('data/sources.json', 'data/raw', chunk_size=120, overlap=24)
    fitted = fit_token_budget(naive, tokenizer, max_tokens=256, overlap_tokens=32)
    before = [len(tokenizer.encode(c['text'], truncation=False)) for c in naive]
    after = [len(tokenizer.encode(c['text'], truncation=False)) for c in fitted]
    seeds = json.loads(Path('data/tutoring_signup_seeds.json').read_text(encoding='utf-8'))
    seed = next(s for s in seeds if s['source_id'] == 'arc-peer-education-signup')
    html_path = Path('data/raw/arc-peer-education-signup.html')
    html = html_path.read_text(encoding='utf-8')
    unscoped = extract_main(html, seed['url'], keep_links=True,
                            content_selector=seed.get('content_selector'))
    scoped = extract_main(html, seed['url'], keep_links=True,
                          content_selector=seed.get('content_selector'),
                          exclude_selector=seed.get('exclude_selector'))
    route = 'https://web.penjiapp.com/schools/duke/communities/peer-tutoring'
    report = {
        'reviewer': 'OpenAI Codex', 'date': '2026-12-06',
        'note': 'Input-quality measurements, not QA accuracy. Same local snapshots/tokenizer; no corpus, index, or model writes.',
        'token_budget': {'model': model, 'limit_including_special_tokens': 256,
                         'word_window_size': 120, 'word_overlap': 24,
                         'before_windows': len(naive), 'before_over_limit': sum(n > 256 for n in before),
                         'before_max_tokens': max(before), 'after_windows': len(fitted),
                         'after_over_limit': sum(n > 256 for n in after), 'after_max_tokens': max(after)},
        'html_scope': {'source': seed['url'], 'excluded_selector': seed.get('exclude_selector'),
                       'before_study_connect_mentions': unscoped.casefold().count('study connect'),
                       'after_study_connect_mentions': scoped.casefold().count('study connect'),
                       'before_peer_tutoring_route_retained': route in unscoped,
                       'after_peer_tutoring_route_retained': route in scoped,
                       'before_enrollment_condition_retained': 'currently enrolled' in unscoped,
                       'after_enrollment_condition_retained': 'currently enrolled' in scoped},
        'sha256': {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in
                   (Path(__file__), Path('src/ingest.py'), Path('src/collect_resources.py'),
                    Path('data/sources.json'), html_path, Path('data/tutoring_signup_seeds.json'))}}
    assert report['token_budget']['after_over_limit'] == 0
    assert report['html_scope']['after_peer_tutoring_route_retained']
    assert report['html_scope']['after_enrollment_condition_retained']
    examples = sorted(zip(before, naive), key=lambda pair: pair[0], reverse=True)[:3]
    (output/'oversized_examples.json').write_text(json.dumps(
        [{'tokens': count, 'chunk': chunk} for count, chunk in examples], indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    (output/'unscoped_arc.txt').write_text(unscoped, encoding='utf-8')
    (output/'scoped_arc.txt').write_text(scoped, encoding='utf-8')
    (output/'summary.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
