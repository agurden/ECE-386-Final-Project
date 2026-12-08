# Collecting the first sources

Start with two or three official pages about one undergraduate topic, such as academic support. Review the publisher, audience, dates, and applicability of each page. A Duke hostname alone does not guarantee that a page states current undergraduate policy.

1. Open and read each official page.
2. Save the relevant main text as a UTF-8 `.txt` file in `data/raw/`. Preserve headings and policy qualifications; remove navigation and unrelated footer text. This first implementation accepts text files only, not HTML or PDF.
3. Add one entry per document to `data/sources.json`. Replace all example values below with the actual reviewed source information. Use the date you accessed the page.

```json
[
  {
    "source_id": "replace-with-unique-id",
    "title": "Replace with actual page title",
    "url": "https://REPLACE.duke.edu/REPLACE",
    "accessed_at": "2026-11-27",
    "file": "replace-with-saved-text.txt"
  }
]
```

The example is a schema illustration, not a verified source. The real inventory starts empty to avoid presenting invented policy text as Duke evidence.

Run `py src/ingest.py` from the project root. Inspect `data/processed/chunks.jsonl`: each line contains one chunk with a stable ID, title, original URL, access date, and text. These fields will let retrieval results carry citations into the eventual answer prompt.

The current splitter uses 120-word windows with 24 words of overlap. The initial 200/40 configuration exceeded MiniLM's 256-token limit on policy text; the indexer caught this, and shorter windows were used rather than silently truncating text. Word windows may still split sentences and policy qualifications, and words are not model tokens. IDs are stable only while the source ID, text, and chunk settings stay the same.

The selected-section collector `src/collect_bulletin.py` is historical. The current corpus uses `src/collect_catalog.py` for all bulletin content pages and `src/collect_resources.py` for curated HTML resources. `src/collect_departmental.py` verifies the three ECE PDF editions. `src/audit_coverage.py` builds the program inventory; `src/collect_program_guides.py` visits its official departmental starting pages and related planning-guide links. `data/program_guide_overrides.json` records researched replacements for stale links. Run `--overrides-only` to apply those corrections without repeating the full discovery pass. Discovery and page collection do not establish current/cohort applicability; inspect the coverage ledger and source documents before relying on them.

Ingestion now uses the fast tokenizer selected by `--fit-model` (MiniLM by default). It retains the 120/24 word-window baseline, then uses character offsets to split oversized windows into overlapping spans that fit 256 tokens including special tokens. This was needed for PDF form fields and dense course codes, where word counts alone did not bound token counts. The indexer independently checks the limit. There is no silent truncation.

Full catalog extraction clips each page at program/course/policy heading positions and reads each region in visual order. This avoids the bulletin's out-of-order PDF objects mixing neighboring course descriptions. Tables and diagram relationships remain evaluation concerns. Source metadata and text are preserved separately; editorial scope/cohort notes are not Duke-authored policy text.

Rebuild the index after ingestion. Unchanged-text embeddings are reused for the same model identifier; use `--fresh` after changing weights under the same name. Do not change the chunk file during a build; the indexer checks its fingerprint before writing. Source URLs, snapshot hashes, and collection dates are recorded in the inventory/reports. See `docs/source_inventory.md` for current scope.
