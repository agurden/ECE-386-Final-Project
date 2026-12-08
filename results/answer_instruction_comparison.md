# Controlled answer-instruction experiment

November 28, 2026. Implemented and reviewed by OpenAI Codex. This is a post-hoc
AI review of development examples, not student verification or held-out accuracy.

## Decision

**Keep the previous baseline prompt as the default.** Two instruction revisions
added useful details in some answers but did not improve strict full-answer
success, and introduced regressions. Neither is promoted as an improvement.
Both candidate prompts, outputs and per-case scores are preserved for review.

## What was tested

- `models/prompts/requirements-v1.txt`: expanded checklist, exact AND/OR and
  prerequisite-direction rules, academic-year source anchoring, explicit source
  conflicts and partial-answer labels. Full pipeline rerun on 20 development cases.
- `models/prompts/requirements-v2.txt`: shorter revision, with less blanket
  abstention for uncertain completeness and ordinary support questions. Generated
  against the exact saved baseline passages using `src/evaluate_prompt.py`.
- `models/prompts/baseline.txt`: previous prompt, restored in `src/answer.py`.

Both trials used the same Gemma model and settings as `retrieval-v4`, including
temperature 0, context 4096 and output allowance 1024. The first trial's metadata
verified unchanged question, source, chunk, index, retrieval, scope and config
hashes. All 20 saved evidence sets in **both** trials have identical chunk IDs and
texts to the baseline, verified programmatically. No retrieval changes, new
sources, fine-tuning or reserved-question testing occurred.

## AI-reviewed results

| Measure | Baseline (`retrieval-v4`) | Longer prompt | Shorter prompt |
|---|---:|---:|---:|
| Fully correct, complete and supported answers | 6/15 | 6/15 | 6/15 |
| All factual claims correct | 10/15 | 7/15 | 8/15 |
| Complete answers | 6/15 | 6/15 | 6/15 |
| Claims supported by cited passages | 10/15 | 9/15 | 10/15 |
| False abstentions on answerable questions | 0/15 | 2/15 | 1/15 |
| Errors, retained in denominators | 0/20 | 0/20 | 3/20 |
| Correct abstention on unanswerable questions | 5/5 | 5/5 | 5/5 |

Fifteen questions are answerable in the corpus and five are not. All 20 cases
were scored, with no blank cells. Errors receive zero answer-quality scores.
Both trials retained the same provisional reference summaries and scoring rubric.
Borderline scores remain subjective: for example, a reproduced flat prerequisite
list receives partial correctness when it fails to clarify alternatives, while
an explicit false AND grouping is materially wrong. Student confirmation remains
pending. These small, repeatedly used examples cannot establish general accuracy.

Two of the six full-answer successes are deterministic handbook lookups, not
Gemma generations. Ordinary RAG full-answer success remains 4/13 for all three
conditions. Two abstentions are private-record guards; three are model responses.
In the shorter-prompt replay the four deterministic results were **reused and
labeled**, not rerun. The other sixteen responses were newly generated. Do not
compare replay timing to end-to-end pipeline timing.

## Observations

- The longer checklist includes previously missing COMPSCI330 and elective
  restrictions, but still changes the CS math alternative groups incorrectly.
- It includes certificate experiences but combines the E-Portfolio label with
  subsequent sequencing prose and still omits the application deadline.
- Neither revision reliably fixes the ECE230L prerequisite relationship.
- The longer version abstains on free tutoring and accommodation requests.
  Missing free-cost evidence makes tutoring caution understandable at the
  retrieved-passage level, but the question remains answerable in the corpus.
  Accommodation instructions are directly present, so that abstention is a
  generation regression.
- The shorter version fails numeric-citation validation for q04, q08 and q14.
  Those are application failures, not answers assumed to be correct without
  citations. The replay preserves their passages for diagnosis.

The result supports changing the next experiment rather than adding more rules
to this prompt. Candidate directions are structured extraction of requirement
groups before rendering, or a stronger local generator with the same evidence.
Neither has been implemented in this step.

## Artifacts and verification

See `results/evaluation/answer-instructions-v1/` and `answer-instructions-v2/` for
answers, metadata, `ai_review.json` reference/source notes and hashes, and filled
`ai_review_scores.csv`. Original run files and student-review fields are unchanged.

The reusable replay command rejects reserved splits, preserves evidence on
generation failures, records baseline/prompt/config provenance and labels reused
deterministic results. It accepts an existing development run and a prompt file:

```powershell
.\.venv\Scripts\python.exe src/evaluate_prompt.py --baseline results/evaluation/retrieval-v4 --prompt models/prompts/requirements-v2.txt --output-dir results/evaluation/my-prompt-trial
```

Use a new output directory for every run. All **40 software tests pass** after
restoring the default. Software tests check mechanics, not academic correctness.
