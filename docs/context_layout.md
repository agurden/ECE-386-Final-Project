# Requirement-overview context

An ordinary RAG system can retrieve the right page and still generate an
incomplete answer. This experiment changes source presentation and the pretrained
generator; it does not train a model or store academic answers as code.

## Context preparation

The overview profile enables two optional flags in `src/answer.py`:

- `prefer_degree_overview`: for a broad major/degree question, use the highest
  ranked complete `Degree Requirements` overview when available. A catalog's
  major-only list can use different grouping from the whole degree, so it is not
  automatically merged into that overview. Specific course queries, comparisons,
  explicit entry terms and missing/incomplete overviews retain their evidence.
- `preserve_source_layout`: look for a local HTML sidecar alongside the original
  text snapshot. `src/context_layout.py` locates the matching accordion section,
  verifies that all its normalized words exactly equal the retrieved section,
  and renders the original nested lists. A second comparison checks that the
  rendered text has the same words after removing the added bullet markers.

The layout code does not recognize ECE course names, credit totals or requirement
categories. It renders source structure. Missing HTML, unsupported markup or a
changed source section leaves the indexed passage unchanged. It never fetches
websites during a question or adds facts from a newer page.

```mermaid
flowchart LR
    A[MiniLM and BM25 retrieve evidence] --> B[Select complete overview when appropriate]
    B --> C[Verify HTML words match retrieved words]
    C --> D[Preserve nested list layout]
    D --> E[Pretrained Gemma generates a cited answer]
    E --> F[Check JSON and citation IDs]
```

The ECE HTML layout snapshot is `data/raw/ece-degree-planning.html`. Its relevant
section matches the already indexed November text exactly; only the layout was
captured separately in December. No index rebuild is required. The HTML file is
Duke-authored evidence, not AI-authored academic content. Its UTF-8 decoded text
hash is recorded as `context_layout_sha256` when used. `context_layout` marks the
successful restoration, and `retrieval_candidates` retains the original evidence
before optional selection/formatting. Saved runs include full model input text.

## Model and limitations

`models/gemma3-overview.json` uses the already-installed Gemma 3 12B, the same
MiniLM index, the same inference settings and a source-faithful overview prompt.
The reviewed profile was copied to the default `models/gemma3.json`; the preceding
default was preserved byte-for-byte as `models/gemma3-4b.json`.
The frozen-evidence checks in `results/archive/development/ece-verified-layout-trial.json` covered two
ECE question phrasings. These were combined context/model/prompt experiments;
they do not establish which individual change caused the improvement or that
12B is better on all Duke questions. The broader historical model comparison
did not improve strict full-answer accuracy.

The profile has no table of academic answers, fine-tuning, private student records
or source-rule renderer. Category coverage, source qualifications, prerequisite
logic and citations still need factual review. Numeric citation validation checks
IDs, not whether every generated claim follows from a source. The larger model
is slower on the tested laptop; keep actual timings with the reviewed examples.

AI-generated code and experiments are documented in `ATTRIBUTION.md`. Tests in
`tests/test_context_layout.py` check word/provenance integrity, list depth,
changed-source fallback, local path boundaries and context-selection scope.
