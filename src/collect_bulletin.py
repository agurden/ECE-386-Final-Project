"""Collect requested sections from the official 2026-27 Duke bulletin PDF."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, bulletin expansion step.
from pathlib import Path
import argparse
from datetime import datetime
import hashlib
import json
import re
from urllib.request import urlopen
from zoneinfo import ZoneInfo


PDF_URL = "https://coursedog-static-public.s3.us-east-2.amazonaws.com/duke_peoplesoft/2026-27-Undergraduate-Bulletin.pdf"
PDF_PATH = Path("data/raw/2026-27-undergraduate-bulletin.pdf")
ROOT = "https://undergraduate.bulletins.duke.edu"
SECTIONS = {
    "A.4": ("University Policies", "/about-duke/policies"),
    "A.5": ("University Resources", "/about-duke/resources"),
    "B.5": ("Academic Guidance & Support", "/pages/SKHaL2QwEk8jLVfDdFtZ"),
    "C.1": ("General Academic Policies", "/policies-procedures/general"),
    "C.2": ("Courses & Registration", "/policies-procedures/courses-registration"),
    "C.3": ("Grading & Grade Requirements", "/policies-procedures/grades"),
    "C.4": ("Credit for Courses Taken Elsewhere", "/policies-procedures/transfer-entrance-credit"),
}


def extract_pages(pages):
    """Keep selected section bodies, excluding outlines and neighboring sections.

    Input is (one-based PDF page number, extracted page text). A subsection
    heading activates body extraction; a different major section ends it.
    Preserve cross-page continuation and all policy qualifications in that body.
    """
    active = None
    body_started = False
    documents = []
    for number, text in pages:
        segments = {}
        page_lines = text.splitlines()
        if page_lines and page_lines[-1].strip() == str(number):
            page_lines.pop()  # Remove a plain numeric footer, if present.
        for line in page_lines:
            line = line.strip()
            if line == "Duke University" or re.fullmatch(r"\d+\s*/\s*\d+", line):
                continue
            major = re.match(r"^([A-Z]\.\d+)\.\s", line)
            if major and major[1] != active:
                active = major[1]
                body_started = False
            subsection = re.match(r"^([A-Z]\.\d+)\.[a-z]\.\s", line)
            if subsection:
                active = subsection[1]
                body_started = True
            if active in SECTIONS and body_started and line:
                # Drop redundant parent headings printed between subsections.
                if not major:
                    segments.setdefault(active, []).append(line)
        for section, lines in segments.items():
            documents.append((section, number, "\n".join(lines)))
    return documents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-qa", action="store_true", help="Render representative pages for visual extraction review")
    args = parser.parse_args()
    if not PDF_PATH.exists():
        with urlopen(PDF_URL, timeout=120) as response:
            PDF_PATH.write_bytes(response.read())
    from pypdf import PdfReader
    reader = PdfReader(PDF_PATH)
    # The selected sections are within PDF pages 7-55 in this fixed edition.
    # Start after the table of contents, which repeats section headings.
    pages = [(i + 1, page.extract_text() or "") for i, page in enumerate(reader.pages[6:55], 6)]
    documents = extract_pages(pages)
    if {section for section, _, _ in documents} != set(SECTIONS):
        raise ValueError("Bulletin layout changed: did not find all seven selected sections")
    # A cached PDF keeps its original local download date, not today's date.
    accessed = datetime.fromtimestamp(PDF_PATH.stat().st_mtime, ZoneInfo("America/New_York")).date().isoformat()
    manifest_path = Path("data/sources.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    # Refresh this collector's records while preserving unrelated sources.
    manifest = [s for s in manifest if s.get("collector") != "bulletin-pdf-v1"]
    for section, page, text in documents:
        source_id = f"bulletin-{section.lower().replace('.', '')}-p{page:03d}"
        title = f"2026-27 {section}. {SECTIONS[section][0]} (PDF page {page})"
        filename = source_id + ".txt"
        Path("data/raw", filename).write_text(title + "\n\n" + text + "\n", encoding="utf-8")
        manifest.append({"source_id": source_id, "title": title,
                         "url": ROOT + SECTIONS[section][1], "accessed_at": accessed,
                         "file": filename, "academic_year": "2026-2027",
                         "pdf_url": PDF_URL, "pdf_page": page, "collector": "bulletin-pdf-v1"})
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    report = {"pdf_url": PDF_URL, "sha256": hashlib.sha256(PDF_PATH.read_bytes()).hexdigest(),
              "accessed_at": accessed, "total_pdf_pages": len(reader.pages),
              "extracted_documents": len(documents),
              "sections": {key: sorted({p for s, p, _ in documents if s == key}) for key in SECTIONS}}
    Path("docs/bulletin_snapshot.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if args.render_qa:
        import pymupdf
        output = Path("tmp/pdfs")
        output.mkdir(parents=True, exist_ok=True)
        with pymupdf.open(PDF_PATH) as pdf:
            for key, numbers in report["sections"].items():
                number = numbers[0]
                # First pages may begin in the preceding section; the extraction
                # state machine clips those neighboring paragraphs from the corpus.
                pdf[number - 1].get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5)).save(output / f"bulletin-{key}-{number}.png")


if __name__ == "__main__":
    main()
