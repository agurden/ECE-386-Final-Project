"""Download the explicitly curated official Duke resource pages, without crawling."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, resource expansion step.
from datetime import datetime
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse, urljoin
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup


def check_url(url):
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme != "https" or not (host == "duke.edu" or host.endswith(".duke.edu")):
        raise ValueError(f"Not an official HTTPS Duke URL: {url}")


def extract_main(html, base_url=None, keep_links=False, content_selector=None, exclude_selector=None):
    """Keep main content, including hidden accordion bodies, and table row order."""
    soup = BeautifulSoup(html, "html.parser")
    main = soup.select_one(content_selector) if content_selector else (soup.select_one("main") or soup.select_one('[role="main"]'))
    if main is None:
        raise ValueError("No main-content container; review this page before adding it")
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, tutoring signup evidence repair.
    # Curated sections can share a page with other services. Keep their evidence
    # separate; the downloaded HTML remains complete for later inspection.
    if exclude_selector:
        for node in main.select(exclude_selector):
            node.decompose()
    # Nicholas School renders program requirement panels after its short <main>.
    # Include this explicit program-content region, not the surrounding site body.
    for panel in soup.select('.node--type-program.node--view-mode-post-content'):
        if main not in panel.parents:
            main.append(panel)
    for node in main.select('script, style, noscript, nav, aside, footer, form, [role="navigation"], .breadcrumb, .breadcrumbs'):
        node.decompose()
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, campus resources expansion.
    # Preserve public action URLs as evidence; never follow them or submit forms.
    if keep_links:
        for anchor in main.select('a[href]'):
            target = urljoin(base_url or '', anchor['href'])
            if urlparse(target).scheme in ('https', 'http') and target != anchor.get_text(' ', strip=True):
                anchor.append(soup.new_string(' (' + target + ')'))
    for row in main.select("tr"):
        cells = row.find_all(["th", "td"], recursive=False)
        if cells:
            row.replace_with(soup.new_string("\n" + " | ".join(c.get_text(" ", strip=True) for c in cells) + "\n"))
    lines = [re.sub(r"\s+", " ", line).strip() for line in main.get_text("\n").splitlines()]
    return "\n".join(line for line in lines if line and '{{' not in line and '}}' not in line
                     and line.casefold() not in {'loading...', 'clear selections', '×'})


def merge_sources(existing, additions):
    """Replace matching IDs and retain all independently collected records."""
    ids = [source["source_id"] for source in additions]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate resource IDs")
    return [source for source in existing if source["source_id"] not in ids] + additions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seeds', type=Path, default=Path('data/resource_seeds.json'))
    parser.add_argument('--report', type=Path, default=Path('docs/resource_snapshot.json'))
    parser.add_argument('--keep-links', action='store_true')
    args = parser.parse_args()
    seeds = json.loads(args.seeds.read_text(encoding="utf-8"))
    documents, additions, report = [], [], []
    for seed in seeds:
        if not seed.get('enabled', True):
            print(f"Skipped {seed['source_id']}: {seed.get('exclusion_reason', 'disabled')}", flush=True)
            continue
        check_url(seed["url"])
        if not re.fullmatch(r"[a-z0-9_-]+", seed["source_id"]):
            raise ValueError("Invalid resource ID")
        request = Request(seed["url"], headers={"User-Agent": "DukeAcademicAssistantCourseProject/0.1"})
        with urlopen(request, timeout=60) as response:
            final_url = response.geturl()
            check_url(final_url)
            raw = response.read()
            encoding = response.headers.get_content_charset() or "utf-8"
        text = extract_main(raw.decode(encoding), final_url, args.keep_links,
                            seed.get('content_selector'), seed.get('exclude_selector'))
        if len(text.split()) < 30 or seed["required_text"].casefold() not in text.casefold():
            raise ValueError(f"Missing substantive content or expected phrase: {seed['source_id']}")
        accessed = datetime.now(ZoneInfo("America/New_York")).date().isoformat()
        filename = seed["source_id"] + ".txt"
        documents.append((filename, seed["title"] + "\n\n" + text + "\n"))
        documents.append((seed['source_id'] + '.html', raw))
        additions.append({"source_id": seed["source_id"], "title": seed["title"], "url": final_url,
                          "accessed_at": accessed, "file": filename, "scope_note": seed["scope_note"],
                          "collector": "resource-html-v1"})
        report.append({"source_id": seed["source_id"], "url": final_url, "requested_url": seed["url"],
                       "accessed_at": accessed, "html_sha256": hashlib.sha256(raw).hexdigest(),
                       "text_sha256": hashlib.sha256(documents[-2][1].encode("utf-8")).hexdigest(),
                       "html_file":seed['source_id'] + '.html',
                       "exclude_selector":seed.get('exclude_selector'),
                       "accessed_at":accessed, "links_retained":args.keep_links,
                       "words": len(text.split()), "scope_note": seed["scope_note"]})
        print(f"Validated {seed['source_id']}: {len(text.split())} words", flush=True)
    # Validate all pages before changing any saved text or inventory records.
    manifest_path = Path("data/sources.json")
    merged = merge_sources(json.loads(manifest_path.read_text(encoding="utf-8")), additions)
    for filename, text in documents:
        destination = Path('data/raw', filename)
        if isinstance(text, bytes):
            destination.write_bytes(text)
        else:
            destination.write_text(text, encoding='utf-8', newline='')
    manifest_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(additions)} resources; inventory now has {len(merged)} records.")


if __name__ == "__main__":
    main()
