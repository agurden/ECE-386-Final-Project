# Baseline evaluation

## December 6 final check

The five reserved questions have now been used once with the frozen selected
12B configuration. Results and explicitly attributed AI scores are in
`results/evaluation/final-reserved-20261206/`; the report is
`results/final_evaluation.md`. `final_reserved_references.json` records source
checks performed before generation. Abigail reported reviewing the evaluation on
December 7; the later status is in `results/student_review_20261207.json`.
Original frozen references and blank score sheets retain their historical labels;
no independent student rescoring or pre-run verification is newly asserted.
These questions are no longer an unused set for further tuning. Future changes
need fresh final questions or must describe reuse as development testing.

AI-assisted setup: OpenAI Codex; see ATTRIBUTION.md, evaluation setup.

`questions.json` contains 20 development questions and five reserved questions.
Some development questions were already used during debugging. They are not
unseen examples. The original setup kept the five final questions reserved; they
were run once on December 6 and must not be reused to tune the selected system.
Five examples are a small final check, not strong evidence
of general accuracy. If you inspect failures and change the system using them,
they become development examples too.

## 1. Review the references first

Every case is deliberately marked `draft_needs_student_review`. Candidate sources
are title matches from the local inventory, not verified supporting evidence.
Some candidates may be absent or irrelevant. Read the local source files under
`data/raw/` and their official URLs, including adjacent PDF pages as needed.
Check school, academic year, entering cohort, exclusions, and complete requirements.
Use the downloaded snapshot as the evaluation version; record any newer website
differences instead of silently changing the target.

For each case, write `reference_answer`, split `required_checks` into individual
essential facts, fill `verified_source_ids`, and record `reviewer` and `reviewed_at`.
Then change `reference_status` to `student_reviewed`. For abstentions, document
why the corpus cannot establish the answer; no supporting source ID is needed.
Expected behavior is also a draft: revise it if source inspection contradicts it.
Freeze these references before inspecting model answers. Do not derive the gold
answer from the assistant's response. New references/splits require a new run.

## 2. Run from the project directory

Ollama must be running with the configured model (`gemma3:12b` by default);
the existing local index must be built. The original 4B baseline remains available
with `--config models/gemma3-4b.json`.

```powershell
.\.venv\Scripts\python.exe src/evaluate.py --list
.\.venv\Scripts\python.exe src/evaluate.py
```

The runner creates a new timestamped folder under `results/evaluation/`. It saves
`answers.json` (full case, answer and retrieved evidence), `answers.csv` (blank
human scores), and `metadata.json` (configuration and source/index/code hashes).
It checkpoints JSON after every question and records errors without stopping.
An interrupted run can have partial JSON and no CSV; rerun into a new folder.
Errors stay in the evaluation denominator. No subjective scores are automated.

Only after freezing the final system, run the reserved set once:

```powershell
.\.venv\Scripts\python.exe src/evaluate.py --split reserved
```

## 3. Score manually

Read each JSON response and its passages, then fill its CSV row:

| Column | Scores |
|---|---|
| retrieval | 0: no necessary evidence; 1: some; 2: all essential evidence present |
| correctness | 0: materially wrong; 1: partly correct; 2: all claims correct |
| completeness | 0: core answer missing; 1: important omissions; 2: all essential reference facts |
| citations | 0: missing/unsupported; 1: partly supported; 2: every factual claim supported by its cited passages |
| behavior | 0: wrong answer-versus-abstain decision; 1: correct decision |

Use `NA` for retrieval/correctness/completeness/citations on expected-abstention
cases; score behavior and explain in notes. For answerable cases that abstain,
correctness/completeness/citations are 0; score retrieval by the actual passages.
For runtime errors, behavior is 0 and answer-quality scores are 0 on answerable
cases; retrieval is `NA` if no evidence was saved. Never drop an error silently.
Keep blank cells unscored; do not treat them as zero. Explain partial scores.

Report each metric separately with its eligible denominator, number reviewed,
and number unscored. Retrieval success is the fraction of scored answerable
cases receiving 2; full answer success requires correctness, completeness and
citations all equal 2. Report abstention behavior separately for answerable and
unanswerable cases, plus runtime errors. Do not merge everything into one accuracy.
Do not publish reference-based accuracy for unreviewed draft cases.

Separate ordinary RAG generations from `verified_handbook_metadata_lookup` and
private-record guard cases using the saved result fields. These evaluate the
whole assistant, but metadata/guard successes do not demonstrate Gemma quality.
Use identical frozen questions/references and corpus to compare future models.

The optional `models/gemma3-structured.json` returns `answer_mode: structured_source_rendering` for
covered ECE prerequisite/CS BS questions, with `model: null` and zero generation
time. Score those as deterministic system outputs, separately from generated
answers; a successful partial answer must retain its scope and missing-evidence
warning. The runner records the structured artifact, seeds and renderer code
hashes. Use `--config models/gemma3-rag.json` to measure the original ordinary-RAG
path (a historical baseline), or `--config models/gemma3-structured-rag.json` to measure generation over
structured evidence. The seven-case renderer pilot is not the reserved final set.
