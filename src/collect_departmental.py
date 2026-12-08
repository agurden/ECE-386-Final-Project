"""Collect official departmental planning materials with cohort provenance."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, departmental resources step.
from urllib.request import urlopen
import re
import json
from pathlib import Path
from datetime import datetime
import hashlib
from zoneinfo import ZoneInfo
import pymupdf

PAGE = "https://ece.duke.edu/students/bse-degree-planning/"
DOCUMENTS = [
    {"alias": "Duke-ECE-ugrad-handbook-newest", "title": "ECE Undergraduate Handbook v1.1 (2026-27)",
     "cohort": "Students matriculating Fall 2025 or later", "academic_year": "2026-2027",
     "required_text": "For Students Matriculating Fall 2025 or Later"},
    {"alias": "ECE-ugradh-F25-preF25", "title": "ECE Undergraduate Handbook v1.0 (2025-26, earlier entrants)",
     "cohort": "Students matriculating Summer 2025 or before", "academic_year": "2025-2026",
     "required_text": "For Students Matriculating Summer 2025 or Before"},
    {"alias": "CS-ECEF25-Base", "title": "ECE Major Requirements Checksheet (2026-27 v1.0)",
     "cohort": "Students matriculating Fall 2025 or later", "academic_year": "2026-2027",
     "required_text": "Fall 2025"},
]


def public_box_pdf(alias):
    """Use an anonymously downloadable shared link listed by the department."""
    shared_url = "https://duke.box.com/v/" + alias
    with urlopen(shared_url, timeout=60) as response:
        html = response.read().decode("utf-8")
    if not re.search(r'can_download\\?":true', html):
        raise ValueError("Public download unavailable; do not attempt authenticated access")
    item_id = re.search(r'itemID\\?":(\d+)', html)[1]
    shared_name = re.search(r'sharedName\\?":\\?"([^"\\]+)', html)[1]
    download = f"https://duke.app.box.com/index.php?rm=box_download_shared_file&shared_name={shared_name}&file_id=f_{item_id}"
    with urlopen(download, timeout=60) as response:
        pdf = response.read()
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("Public link did not return a PDF")
    return shared_url, pdf


def main():
    folder = Path("data/raw/departmental")
    folder.mkdir(parents=True, exist_ok=True)
    additions, files, report = [], [], []
    for spec in DOCUMENTS:
        shared_url, raw = public_box_pdf(spec["alias"])
        with pymupdf.open(stream=raw, filetype="pdf") as pdf:
            first_page = pdf[0].get_text(sort=True)
            if spec["required_text"] not in first_page:
                raise ValueError(f"Document/cohort changed: {spec['alias']}; inspect before indexing")
            accessed = datetime.now(ZoneInfo("America/New_York")).date().isoformat()
            files.append((folder / (spec["alias"] + ".pdf"), raw))
            count = 0
            for i, page in enumerate(pdf):
                text = page.get_text(sort=True).strip()
                if not text:
                    continue
                source_id = f"ece-{spec['alias'].lower()}-p{i + 1:03d}"
                title = f"{spec['title']} - {spec['cohort']} (PDF page {i + 1})"
                filename = f"departmental/{source_id}.txt"
                files.append((Path("data/raw", filename), (title + "\n\n" + text + "\n").encode("utf-8")))
                additions.append({"source_id": source_id, "title": title, "url": PAGE,
                                  "accessed_at": accessed, "file": filename, "cohort": spec["cohort"],
                                  "academic_year": spec["academic_year"], "pdf_url": shared_url,
                                  "pdf_page": i + 1, "collector": "ece-departmental-v1"})
                count += 1
            report.append({"title": spec["title"], "cohort": spec["cohort"], "url": shared_url,
                           "discovered_on": PAGE, "accessed_at": accessed,
                           "sha256": hashlib.sha256(raw).hexdigest(), "pages": len(pdf), "indexed_pages": count})
    manifest_path = Path("data/sources.json")
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    retained = [s for s in existing if s.get("collector") != "ece-departmental-v1"]
    for path, raw in files:
        path.write_bytes(raw)
    manifest_path.write_text(json.dumps(retained + additions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    Path("docs/departmental_snapshot.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Added {len(additions)} page records from {len(report)} verified ECE documents.")


if __name__ == "__main__":
    main()
