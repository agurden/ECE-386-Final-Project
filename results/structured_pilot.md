# Structured source pilot: development results

Historical generation experiment. The subsequent [deterministic rendering step](rule_rendering.md)
changed the default for covered rules without changing these earlier model results.

November 28, 2026. OpenAI Codex implementation and post-hoc AI scoring. Student
source review is pending; these are seven deliberately selected development
examples, not held-out accuracy or a claim about all programs.

## Completed work

Prepared one CS BS requirement tree and six ECE course records from saved official
sources, retaining hierarchy, course relationship direction, source scope and
provenance. The CS source PDF pages were rendered and inspected. A separate
configuration enables this source-routing pilot while leaving the main default,
MiniLM index, Gemma 3 4B weights, system prompt and inference options unchanged.

Compare prepared evidence using the model-free `structured.py show` command;
compare generated answers with `models/gemma3-structured.json`. This distinction
is important: correct structured data does not prove a correct model summary.

## Observed results

| Case | Baseline | Structured evidence + same 4B model |
|---|---|---|
| CS BS | Wrong math alternatives; missing requirements | More complete course/count coverage, but ambiguous grouping, misleading unit framing and missing qualifications remain |
| ECE230L | Reversed the ECE331L relationship | Correct core direction to ECE110L, but omits minor-guidance scope and partial-evidence caveat |
| ECE110L | Correct prerequisite/corequisite expression | Correct expression and label retained |
| ECE250D | Correct core prerequisite with unrelated design-course details | Direct course-specific answer |
| ECE270DL | Correct prerequisites | Correct prerequisites retained |
| ECE280L | Abstained | Gives the scoped source's core fact, but omits that scope and completeness caveat |
| ECE331L | Correct prerequisite | Correct target-course field and direction |

Using correctness, completeness and supported citations all equal to 2 as strict
success, the count is **4/7 before and 4/7 after**. Final structured responses
have no runtime or citation-format errors. Scores and per-case notes are in
`results/evaluation/structured-pilot-final/ai_review_scores.csv` and `ai_review.json`.

There are useful input-quality and relevance improvements, but no demonstrated
increase in strict full-answer success. In particular, the model still drops
known scope caveats even when clearly present in the input. The pilot therefore
remains **opt-in**, not promoted as a reliable complete advising system. A future
output safeguard or source-grounded display could preserve these limitations
without relying on generation; that is not counted as an improvement here.

## Experiment history and limits

- First trial: one combined CS evidence bundle failed citation validation. Course
  cases completed. Source/compiler snapshots and outputs remain under
  `results/evaluation/structured-pilot-v1/`.
- Second trial: split CS into five coherent sections with their own citation
  labels and source-page provenance. All seven new generations completed.
  Historical/new baseline outputs were reused unchanged and labeled. The compiled
  artifact is snapshotted beside the results and matches the run's recorded hash.
  `compiler_final_snapshot.py` includes the subsequent model-free display CLI and
  old-artifact error message; it is a final-code snapshot, not the exact run-code hash.
- Final check: distinguished 'before' for prerequisite-only fields from 'before
  or alongside' for prerequisite/corequisite fields, then regenerated all seven
  structured answers against the same saved baselines. Strict scores stayed 4/7.
  `structured-pilot-final/` contains matching artifact/compiler snapshots, scores
  and metadata. Verified the source/compiler hashes and unchanged original chunk
  and index hashes. An end-to-end opt-in `answer.py` smoke test also completed
  with the expected target-course field and linked source; its JSON is preserved.
- The experiment changes source preparation, deterministic source selection,
  evidence granularity and context, not only whitespace. It does not isolate a
  learned retrieval improvement. Gemma still generates every structured-arm answer.
- Minor planning guidance is not proof of every enrollment restriction. An absent
  catalog field is not proof of no prerequisites. No historical cohort equivalence
  or private student-record coverage was established.
- The CS semantic section operators are explicitly curated. The compiler handles
  this validated bullet pattern and fails on unrecognized structures; it is not
  ready to process arbitrary departments without review.
- All **48 software tests pass**, including source staleness, target direction,
  parent/child preservation, fallback scope, citation provenance and app routing.
  Software tests do not verify every generated academic claim.

Original sources, the 17,279-chunk index, prior runs, and five reserved evaluation
questions are unchanged. Generated code and AI review are recorded in ATTRIBUTION.md.
