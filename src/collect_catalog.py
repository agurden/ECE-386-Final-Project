"""Extract the full 2026-27 undergraduate bulletin in visual reading order."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, full catalog expansion step.
from pathlib import Path
from datetime import datetime
import hashlib
import json
import re
from zoneinfo import ZoneInfo
import pymupdf

try:
    from .collect_bulletin import PDF_PATH, PDF_URL, ROOT
except ImportError:
    from collect_bulletin import PDF_PATH, PDF_URL, ROOT

COURSE = re.compile(r"^[A-Z][A-Z& /-]*\d+[A-Z0-9-]*\s*[-–]\s")
POLICY = re.compile(r"^[A-Z]\.\d+(?:\.[a-z])?\.\s")


def entity_headings(page):
    """Find program/policy titles and course headers by text and PDF font size."""
    events = []
    for block in page.get_text("dict")["blocks"]:
        previous = None
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["size"] >= 14]
            if not spans:
                previous = None
                continue
            text = " ".join(s["text"].strip() for s in spans).strip()
            size = max(s["size"] for s in spans)
            y = line["bbox"][1]
            kind = "course" if COURSE.match(text) else "policy" if POLICY.match(text) else "program"
            is_entity = size >= 16 or bool(COURSE.match(text)) or bool(POLICY.match(text))
            if is_entity:
                event = {"y": y, "bottom": line["bbox"][3], "title": text, "kind": kind}
                events.append(event)
                previous = event
            elif previous and y - previous["bottom"] < 5:
                # Long titles may wrap over multiple lines in the same block.
                previous["title"] += " " + text
                previous["bottom"] = line["bbox"][3]
    return sorted(events, key=lambda event: event["y"])


def clean_text(text):
    lines = [line.strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line and line != "Duke University"
                     and not re.fullmatch(r"\d+\s*/\s*\d+", line))


def split_page(page, previous):
    """Clip at entity boundaries; keep continuation context from the prior page.

    Spatial sorting matters: this PDF stores several course headings before their
    bodies in object order, which would associate descriptions with wrong courses.
    """
    events = entity_headings(page)
    current = previous
    top = 45.0
    segments = []
    for event in events + [{"y": page.rect.height - 30}]:
        bottom = max(top, event["y"] - 0.5)
        text = clean_text(page.get_text("text", clip=pymupdf.Rect(20, top, page.rect.width - 20, bottom), sort=True))
        if text:
            segments.append((current["title"], current["kind"], text))
        if "title" in event:
            current = {"title": event["title"], "kind": event["kind"]}
            top = event["y"] - 0.5
    return segments, current


def main():
    if not PDF_PATH.exists():
        raise ValueError("Run src/collect_bulletin.py first to download the official PDF snapshot")
    accessed = datetime.fromtimestamp(PDF_PATH.stat().st_mtime, ZoneInfo("America/New_York")).date().isoformat()
    output = Path("data/raw/catalog")
    output.mkdir(parents=True, exist_ok=True)
    additions = []
    coverage = {"pages": [], "course_titles": set(), "program_titles": set(), "policy_titles": set()}
    current = {"title": "About Duke", "kind": "policy"}
    with pymupdf.open(PDF_PATH) as document:
        total_pages = len(document)
        # Cover and contents are navigation rather than substantive source text.
        for i in range(6, len(document)):
            page_number = i + 1
            segments, current = split_page(document[i], current)
            if not segments:
                raise ValueError(f"No text extracted on page {page_number}; review PDF layout")
            coverage["pages"].append(page_number)
            for part, (heading, kind, text) in enumerate(segments):
                source_id = f"catalog-p{page_number:04d}-s{part:02d}"
                title = f"2026-27 Undergraduate Bulletin: {heading} (PDF page {page_number})"
                filename = f"catalog/{source_id}.txt"
                Path("data/raw", filename).write_text(title + "\n\n" + text + "\n", encoding="utf-8")
                additions.append({"source_id": source_id, "title": title, "url": ROOT + "/",
                                  "accessed_at": accessed, "file": filename, "academic_year": "2026-2027",
                                  "pdf_url": PDF_URL, "pdf_page": page_number, "catalog_kind": kind,
                                  "catalog_heading": heading, "collector": "bulletin-full-v1"})
                coverage[kind + "_titles"].add(heading)
            if page_number % 500 == 0:
                print(f"Extracted through PDF page {page_number}/{len(document)}", flush=True)
    manifest_path = Path("data/sources.json")
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    # Full extraction supersedes selected excerpts, without indexing both copies.
    retained = [s for s in existing if s.get("collector") not in ("bulletin-pdf-v1", "bulletin-full-v1")]
    manifest_path.write_text(json.dumps(retained + additions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    report = {"pdf_url": PDF_URL, "sha256": hashlib.sha256(PDF_PATH.read_bytes()).hexdigest(),
              "accessed_at": accessed, "pdf_pages": total_pages, "indexed_pdf_page_range": [7, total_pages],
              "extracted_pages": len(coverage["pages"]), "source_records": len(additions),
              "retained_other_records": len(retained),
              "unique_course_headings": len(coverage["course_titles"]),
              "unique_program_headings": len(coverage["program_titles"]),
              "unique_policy_headings": len(coverage["policy_titles"])}
    Path("docs/catalog_snapshot.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
