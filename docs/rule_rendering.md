# Source-based rule answers

This is an optional experiment, disabled in the restored ordinary-RAG default.
With `models/gemma3-structured.json`, Python formats the bounded pilot records
directly. Other questions continue through
MiniLM retrieval and Gemma generation. This is a reliability mechanism, not
fine-tuning or evidence that Gemma's reasoning improved.

## Covered scope

Current records cover prerequisite questions for ECE110L, ECE230L, ECE250D,
ECE270DL, ECE280L and ECE331L, plus the collected 2026-27 CS BS requirements.
Existing narrow routing still excludes historical/entry-cohort questions and
multi-course comparisons. Private-record guards and handbook routing run first.
Uncovered programs, policies and support questions use the existing RAG path.

## How qualifications survive

`src/structured.py` validates the source hashes and returns typed evidence records.
`src/render_rules.py` renders those records without paraphrasing source leaves:

- Prerequisite/corequisite labels and the source's full AND/OR expression are
  copied with the target course and citation.
- Missing course fields are never translated into 'no prerequisites'. Minor
  planning guidance forces a visible **Partial answer**, an explicit minor-only
  scope, and a statement that complete enrollment requirements are not established.
- The program tree is rendered as a checklist. Paired alternatives remain
  `EITHER ... OR BOTH` with separate choice groups. Credit totals, equivalents,
  restrictions, approval conditions and footnotes stay attached to the source.
- The bounded compiler compares explicitly written CS AI-course IDs in the
  departmental and bulletin sections. A detected difference adds a cited notice;
  the bulletin list remains intact. This is not a general conflict detector and
  does not resolve which entering cohort should follow which source.
- Unknown record kinds/operators, mixed program years and malformed alternatives
  fail rather than silently dropping data. Raw-source or seed changes require
  rebuilding the artifact.

The formatter guarantees preservation of fields it receives, not correctness or
completeness of every source, parser or university policy. Source records and
semantic section operators still need student review before expansion.

## Run and compare

Select the optional rendering configuration explicitly:

```powershell
.\.venv\Scripts\python.exe src/answer.py "What prerequisites does ECE 230L have?" --config models/gemma3-structured.json
.\.venv\Scripts\python.exe src/answer.py "What are the computer science BS requirements in the 2026-27 bulletin?" --config models/gemma3-structured.json
```

These source-card answers do not need a running Ollama model. Other questions
still need the usual local model and embedding setup. No index rebuild is needed.

Configurations retain explicit comparison paths:

| Config | Covered pilot questions | Other questions |
|---|---|---|
| `models/gemma3.json` | Existing RAG | Existing RAG |
| `models/gemma3-structured.json` | Direct source rendering | Existing RAG |
| `models/gemma3-rag.json` | Existing RAG, no pilot routing | Existing RAG |
| `models/gemma3-structured-rag.json` | Gemma summarizes structured evidence | Existing RAG |

The 12B comparison config remains unchanged. Select any config with `--config`.

## Evaluation and attribution

Rendered records have `answer_mode: structured_source_rendering`, `model: null`
and `generation_seconds: 0`. `answer_completeness` distinguishes partial guidance,
source-record summaries and a source-record summary with an unresolved difference.
Do not count these outputs as model-generated QA successes.

`src/check_rendered.py --output-dir NEW_DIRECTORY` runs the seven pilot questions
with the explicit optional rendering config and rejects unexpected model generation. Historical
baseline/generated arms are reused and labeled. Results are in
`results/rule_rendering.md`; code, data curation and AI review are in ATTRIBUTION.md.
