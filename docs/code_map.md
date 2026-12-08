# Code map for the final walkthrough

The active default is ordinary RAG using `models/gemma3.json`. Start at
`src/web.py` or `src/chat.py`; both share the same answer pipeline.

| Component | Responsibility |
|---|---|
| `src/web.py`, `web/` | Local Flask transport, session isolation, HTML/CSS/JS and source cards |
| `src/chat.py` | Bounded question history, standalone follow-up rewrite, fresh answers |
| `src/answer.py` | Scope guards, evidence preparation, Ollama generation, citation-ID checks |
| `src/retrieve.py` | MiniLM index, normalized dense similarity, BM25/RRF and context selection |
| `src/context_layout.py` | Complete degree-overview selection; restore lists only when source words match |
| `src/scope.py` | Cohort applicability and explicitly separate verified-handbook lookup |
| `src/ingest.py` | Cleaning, provenance and tokenizer-budget fitting |
| `src/collect_*.py`, `src/audit_coverage.py` | Optional source collection and coverage audits |
| `src/evaluate.py`, `src/evaluate_chat.py` | Reproducible single-question and conversation outputs |
| `src/tune_retrieval.py`, `src/evaluate_prompt.py` | Historical controlled comparisons |
| `src/summarize_evaluation.py` | Metrics from reviewed scores, with separate denominators |
| `src/analyze_preprocessing.py` | Saved input-quality comparison; does not alter the index |

## Intentionally retained historical utilities

`src/structured.py` and `src/render_rules.py` implement the optional structured
pilot. They are covered by tests and selected only through explicit experimental
configs; the default never uses their rendering path. Their generated outputs
must not be presented as Gemma answer accuracy.

`src/check_structured.py`, `src/check_rendered.py`, `src/check_catalog_answers.py`
and `src/check_campus_resources.py` are development check drivers, not launchers
for the deployed assistant. `src/collect_sources.ps1` is the early small-corpus
collector; use the documented Python collectors for the expanded corpus.
`collect_bulletin.py` remains a dependency of the full-catalog collector.

These utilities remain at their original paths to preserve reproducibility and
historical metadata. Before rerunning any collection/evaluation driver, inspect
its output paths: it may write or refresh data. Tomorrow's demo needs none of them.
Loose trial outputs and old source snapshots are in `results/archive/`, with
a byte-verified path map. Raw evaluation manifests remain unchanged.

AI-assisted documentation: see `ATTRIBUTION.md`, final codebase cleanup.
