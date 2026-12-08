"""Summarize source coverage without treating ingestion as answer accuracy."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, full catalog expansion step.
import json
from pathlib import Path
import re
from urllib.parse import urlparse


def main():
    sources = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    programs = {}
    for source in sources:
        if source.get("catalog_kind") != "program":
            continue
        text = Path("data/raw", source["file"]).read_text(encoding="utf-8")
        match = re.search(r"Program Code:\s*(\S+)", text)
        # A PDF heading alone is not sufficient proof of a program record.
        if not match:
            continue
        code = match[1]
        website_match = re.search(r"Website:\s*(\S+)", text)
        programs[code] = {"program_code": code, "title": source["catalog_heading"],
                          "academic_year": source["academic_year"],
                          "bulletin_start_page": source["pdf_page"],
                          "source_id": source["source_id"],
                          "departmental_website": website_match[1] if website_match else None,
                          "departmental_supplements_verified": code == "U-ECE-BSE",
                          "review_note": "Bulletin ingested; answer quality and cohort applicability require evaluation."}
    counts = {}
    for source in sources:
        collector = source.get("collector", "initial-html")
        counts[collector] = counts.get(collector, 0) + 1
    discovery_path = Path('docs/program_guide_discovery.json')
    discovered = json.loads(discovery_path.read_text(encoding='utf-8'))['records'] if discovery_path.exists() else []
    overrides_path = Path('data/program_guide_overrides.json')
    overrides = json.loads(overrides_path.read_text(encoding='utf-8')) if overrides_path.exists() else []
    def normalize(url):
        parsed = urlparse(url if '://' in url else 'https://' + url)
        return parsed.netloc.lower() + parsed.path.rstrip('/')

    for program in programs.values():
        website = program.get('departmental_website')
        related = [r for r in discovered if program['program_code'] in r.get('program_codes', [])
                   or (website and normalize(website) in (normalize(r['url']), normalize(r.get('final_url', r['url']))))]
        program['departmental_discovery'] = [
            {'url': r.get('final_url', r['url']), 'kind': r['kind'],
             'status': r.get('status', 'failed'), 'source_ids': r.get('source_ids', []),
             **({'error': r['error']} if 'error' in r else {})} for r in related
        ]
        program['departmental_status'] = (
            'ECE documents verified' if program['departmental_supplements_verified'] else
            'Collected; edition/cohort review pending' if any(r.get('source_ids') for r in related) else
            'Not yet collected; inspect discovery failures or source page'
        )
        program['replacement_link_notes'] = [o['reason'] for o in overrides if program['program_code'] in o['program_codes']]
        if any('NOT verified' in note for note in program['replacement_link_notes']):
            program['departmental_status'] = 'Naming/applicability discrepancy; review required'
    report = {"source_records": len(sources), "records_by_collector": counts,
              "distinct_source_urls": len({normalize(s.get('pdf_url', s['url'])).replace('duke.app.box.com', 'duke.box.com') for s in sources}),
              "programs_with_detected_codes": len(programs),
              "programs": sorted(programs.values(), key=lambda p: p["title"]),
              "limitations": ["The 2026-27 bulletin is one edition, not all entry-year requirements.",
                              "Only ECE has manually verified departmental handbook/checksheet editions in this pass; other collected guides need applicability review.",
                              "Course listings do not establish live seats or eligibility for every undergraduate.",
                              "No private degree audit or enrollment data is accessed."]}
    Path("docs/program_coverage.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ['# Undergraduate program resource coverage', '',
             'Program codes come from the 2026-27 bulletin. Collection is not proof that every department resource was found or that a guide applies to every entry year.', '',
             '| Program | Code | Bulletin PDF page | Department guidance status |',
             '| --- | --- | --- | --- |']
    for program in report['programs']:
        title = program['title'].replace('|', '\\|')
        website = program.get('departmental_website')
        if website:
            url = website if website.startswith('https://') else 'https://' + website.removeprefix('http://')
            title = f'[{title}]({url})'
        lines.append(f"| {title} | {program['program_code']} | {program['bulletin_start_page']} | {program['departmental_status']} |")
    lines.extend(['', 'See `program_coverage.json` for discovered documents, source IDs, and failures. Review edition and matriculation-cohort applicability before relying on a departmental guide for individual degree planning.'])
    Path('docs/program_coverage.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f"{len(sources)} source records; {len(programs)} distinct detected program codes.")


if __name__ == "__main__":
    main()
