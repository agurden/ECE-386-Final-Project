"""Visit every detected program's official website and its planning-guide links.

This is a bounded discovery pass, not proof that every departmental document has
been found or that a downloaded guide applies to a particular student cohort.
"""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, program guide discovery step.
from concurrent.futures import ThreadPoolExecutor
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urldefrag, urljoin, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
import pymupdf

try:
    from .collect_resources import check_url, extract_main, merge_sources
except ImportError:
    from collect_resources import check_url, extract_main, merge_sources

GUIDE = re.compile(r"handbook|check\s*(?:list|sheet)|worksheet|degree.?planning|flow\s*chart", re.I)
REQUIREMENTS = re.compile(r"requirements|curriculum|undergraduate|undergrad|major|minor|certificate", re.I)
GRADUATE = re.compile(r"\bgraduate\b|\bph\.?d\b|/graduate/", re.I)
MAX_HTML = 260
MAX_PDF = 80


def canonical_url(url):
    parsed = urlparse(url)
    host = (parsed.hostname or '').replace('duke.app.box.com', 'duke.box.com')
    return host.lower() + parsed.path.rstrip('/')


def reconcile_sources(root=Path('.')):
    """Keep duplicate, proposal, and superseded ECE records out of active search."""
    path = root / 'data/sources.json'
    sources = json.loads(path.read_text(encoding='utf-8'))
    known = {}
    for source in sources:
        if source.get('collector') != 'program-guides-v1':
            known.setdefault(canonical_url(source.get('pdf_url', source['url'])), []).append(source['source_id'])
    discovery_path = root / 'docs/program_guide_discovery.json'
    report = json.loads(discovery_path.read_text(encoding='utf-8'))
    candidates = {source['source_id'] for source in sources if source.get('collector') == 'program-guides-v1'}
    replacements, removed = {}, set()
    reasons = dict(report.get('curation_exclusions_by_record', {}))
    for record in report['records']:
        ids = record.get('source_ids', [])
        key = canonical_url(record.get('final_url', record['url']))
        reason = None
        if key in known:
            replacements.update({source_id: known[key] for source_id in ids})
            reason = 'already_collected_elsewhere'
        elif any(key.endswith('/' + alias) for alias in ('ECE-ugradh-F25', 'ECE-ugradh-F24', 'ECE-ugradh-F23')):
            reason = 'superseded_ece_handbook_reference_only'
        elif re.search(r'founding document|proposed certificate', record.get('label', '') + ' ' + record.get('first_page_excerpt', ''), re.I):
            reason = 'proposal_reference_only'
        elif re.search(r'/(news|events|people|giving)/', urlparse(record.get('final_url', record['url'])).path):
            reason = 'not_a_program_planning_page'
        if reason and ids:
            # A prior pass may already point the ledger to the retained original.
            # Never delete that original when reconciliation is run again.
            removable = set(ids) & candidates
            removed.update(removable)
            reasons[reason] = reasons.get(reason, 0) + len(removable)
            record['status'] = reason
            record['source_ids'] = sorted({other for source_id in ids for other in replacements.get(source_id, [])})
    path.write_text(json.dumps([s for s in sources if s['source_id'] not in removed], indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    report['curation_exclusions_by_record'] = reasons
    report['active_discovered_source_records'] = sum(s.get('collector') == 'program-guides-v1' and s['source_id'] not in removed for s in sources)
    discovery_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print('Curation exclusions:', reasons, flush=True)


def allowed(url):
    host = (urlparse(url).hostname or '').lower()
    return url.startswith('https://') and (host.endswith('.duke.edu') or host == 'duke.edu'
                                          or host in ('duke.box.com', 'duke.app.box.com'))


def download(url):
    request = Request(url, headers={'User-Agent': 'DukeAcademicAssistantCourseProject/0.1'})
    with urlopen(request, timeout=20) as response:
        if not allowed(response.geturl()):
            raise ValueError('Redirect outside allowed official origins')
        raw = response.read(20 * 1024 * 1024 + 1)
        if len(raw) > 20 * 1024 * 1024:
            raise ValueError('Document exceeds 20 MB discovery limit')
        return response.geturl(), raw, response.headers.get_content_charset() or 'utf-8'


def fetch(task):
    try:
        url, raw, encoding = download(task['url'])
        if 'box.com' in urlparse(url).hostname and not raw.startswith(b'%PDF'):
            html = raw.decode(encoding)
            if not re.search(r'can_download\\?":true', html):
                raise ValueError('Box file is not anonymously downloadable')
            item = re.search(r'itemID\\?":(\d+)', html)[1]
            shared = re.search(r'sharedName\\?":\\?"([^"\\]+)', html)[1]
            direct = f'https://duke.app.box.com/index.php?rm=box_download_shared_file&shared_name={shared}&file_id=f_{item}'
            # Download redirects to Box's public CDN; the source was explicitly
            # linked by an official department page and permits public download.
            with urlopen(direct, timeout=30) as response:
                raw = response.read(20 * 1024 * 1024 + 1)
            if len(raw) > 20 * 1024 * 1024 or not raw.startswith(b'%PDF'):
                raise ValueError('Public Box download did not return a supported PDF')
        if raw.startswith(b'%PDF'):
            return {**task, 'final_url': url, 'raw': raw, 'kind': 'pdf'}
        soup = BeautifulSoup(raw.decode(encoding, errors='replace'), 'html.parser')
        heading = soup.find('h1')
        title = heading.get_text(' ', strip=True) if heading else task['label']
        links = []
        for anchor in soup.select('a[href]'):
            label = anchor.get_text(' ', strip=True)
            target = urldefrag(urljoin(url, anchor['href']))[0]
            combined = label + ' ' + target
            if not allowed(target) or GRADUATE.search(combined):
                continue
            score = 2 if GUIDE.search(combined) else 1 if REQUIREMENTS.search(combined) else 0
            if score:
                links.append({'url': target, 'label': label or target.rsplit('/', 1)[-1], 'score': score})
        text = extract_main(str(soup))
        return {**task, 'final_url': url, 'raw': raw, 'kind': 'html', 'title': title,
                'text': text, 'links': sorted(links, key=lambda x: -x['score'])}
    except Exception as exc:
        # Record per-source failures without dropping the successfully collected
        # documents for other programs. No authentication or access bypass is used.
        return {**task, 'kind': 'failed', 'error': f'{type(exc).__name__}: {exc}'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--overrides-only', action='store_true', help='Collect researched corrections/additions without repeating the full discovery pass')
    args = parser.parse_args()
    programs = json.loads(Path('docs/program_coverage.json').read_text(encoding='utf-8'))['programs']
    grouped = {}
    for program in programs:
        website = program.get('departmental_website')
        if not website:
            continue
        url = website if website.startswith('https://') else 'https://' + website.removeprefix('http://')
        if allowed(url):
            grouped.setdefault(url, set()).add(program['program_code'])
    overrides_path = Path('data/program_guide_overrides.json')
    overrides = json.loads(overrides_path.read_text(encoding='utf-8')) if overrides_path.exists() else []
    if args.overrides_only:
        grouped = {}
    for override in overrides:
        grouped.setdefault(override['url'], set()).update(override['program_codes'])
    queue = [{'url': url, 'label': urlparse(url).hostname, 'program_codes': sorted(codes), 'depth': 0}
             for url, codes in sorted(grouped.items())]
    seen = set(grouped)
    results, html_count, pdf_count = [], 0, 0
    folder = Path('data/raw/program_guides')
    folder.mkdir(parents=True, exist_ok=True)
    # Work in bounded rounds, with at most four concurrent public requests.
    for depth in range(3):
        if not queue:
            break
        print(f'Discovery depth {depth}: {len(queue)} URLs', flush=True)
        following = []
        with ThreadPoolExecutor(max_workers=4) as pool:
            for result in pool.map(fetch, queue):
                results.append(result)
                if result['kind'] == 'failed':
                    if depth == 0:
                        root = 'https://' + urlparse(result['url']).hostname + '/'
                        if root not in seen:
                            seen.add(root)
                            following.append({**{k: result[k] for k in ('label', 'program_codes')},
                                              'url': root, 'depth': depth + 1})
                    continue
                if result['kind'] == 'pdf':
                    pdf_count += 1
                    continue
                html_count += 1
                # Guide links get priority; requirements pages are also valid
                # departmental guidance when no separate handbook exists.
                for link in result['links'][:8]:
                    if link['url'] in seen:
                        continue
                    is_pdf = '.pdf' in urlparse(link['url']).path.lower() or 'box.com' in urlparse(link['url']).hostname
                    if is_pdf and pdf_count + sum(t.get('is_pdf', False) for t in following) >= MAX_PDF:
                        continue
                    if not is_pdf and html_count + sum(not t.get('is_pdf', False) for t in following) >= MAX_HTML:
                        continue
                    seen.add(link['url'])
                    following.append({'url': link['url'], 'label': link['label'], 'program_codes': result['program_codes'],
                                      'depth': depth + 1, 'discovered_on': result['final_url'], 'is_pdf': is_pdf})
        queue = following
    accessed = datetime.now(ZoneInfo('America/New_York')).date().isoformat()
    additions, ledger = [], []
    used_urls = set()
    for result in results:
        record = {k: result[k] for k in ('url', 'label', 'program_codes', 'kind', 'depth')}
        if result['kind'] == 'failed':
            record['error'] = result['error']
            ledger.append(record)
            continue
        url = result['final_url']
        if url in used_urls:
            record['status'] = 'duplicate_redirect'
            ledger.append(record)
            continue
        used_urls.add(url)
        key = hashlib.sha256(url.encode()).hexdigest()[:16]
        record.update(final_url=url, sha256=hashlib.sha256(result['raw']).hexdigest(), accessed_at=accessed)
        scope = 'Departmental source; edition and entry-year applicability not yet manually verified. Preserve school, degree, and cohort distinctions.'
        if result['kind'] == 'html':
            text = result['text']
            if len(text.split()) < 30 or not REQUIREMENTS.search(result['title'] + ' ' + text[:1800] + ' ' + url):
                record['status'] = 'navigation_or_insufficient_text'
                ledger.append(record)
                continue
            parts = [(None, result['title'], text)]
        else:
            (folder / (key + '.pdf')).write_bytes(result['raw'])
            try:
                with pymupdf.open(stream=result['raw'], filetype='pdf') as pdf:
                    parts = [(i + 1, result['label'], page.get_text(sort=True).strip()) for i, page in enumerate(pdf)]
                    record['pages'] = len(pdf)
                    record['first_page_excerpt'] = parts[0][2][:1200] if parts else ''
            except Exception as exc:
                record.update(status='pdf_extraction_failed', error=str(exc))
                ledger.append(record)
                continue
        added_ids = []
        for page, title, text in parts:
            if len(text.split()) < 15:
                continue
            source_id = f'program-guide-{key}' + (f'-p{page:03d}' if page else '')
            filename = 'program_guides/' + source_id + '.txt'
            display_title = f'{title} ({urlparse(url).hostname}; applicability unverified)' + (f' (PDF page {page})' if page else '')
            Path('data/raw', filename).write_text(display_title + '\n\n' + text + '\n', encoding='utf-8')
            source_url = url if urlparse(url).hostname.endswith('.duke.edu') else result.get('discovered_on')
            if not source_url or not source_url.startswith('https://') or not urlparse(source_url).hostname.endswith('.duke.edu'):
                continue
            source = {'source_id': source_id, 'title': display_title, 'url': source_url, 'file': filename,
                      'accessed_at': accessed, 'cohort': 'Not manually verified; do not assume current cohort applicability',
                      'scope_note': scope, 'collector': 'program-guides-v1', 'program_codes': result['program_codes']}
            if page:
                source.update(pdf_url=url, pdf_page=page)
            additions.append(source)
            added_ids.append(source_id)
        record.update(status='collected_needs_applicability_review' if added_ids else 'no_extractable_text', source_ids=added_ids)
        ledger.append(record)
    manifest = Path('data/sources.json')
    existing = json.loads(manifest.read_text(encoding='utf-8'))
    manifest.write_text(json.dumps(merge_sources(existing, additions), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    report = {'programs_considered': len(programs), 'unique_starting_urls': len(grouped),
              'limits': {'html_pages': MAX_HTML, 'pdf_documents': MAX_PDF, 'maximum_depth': 2},
              'source_records_added': len(additions), 'records': ledger,
              'limitations': 'Bounded discovery is not an exhaustive handbook audit; collected guides still need edition/cohort review.'}
    if args.overrides_only and Path('docs/program_guide_discovery.json').exists():
        previous = json.loads(Path('docs/program_guide_discovery.json').read_text(encoding='utf-8'))
        replaced = {record['url'] for record in ledger}
        report['records'] = [r for r in previous['records'] if r['url'] not in replaced] + ledger
        report['initial_unique_starting_urls'] = previous.get('initial_unique_starting_urls', previous['unique_starting_urls'])
        report['override_starting_urls'] = len(grouped)
    Path('docs/program_guide_discovery.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    reconcile_sources()
    print(f'Collected {len(additions)} source records from {len(results)} attempted URLs for {len(programs)} programs.')


if __name__ == '__main__':
    main()
