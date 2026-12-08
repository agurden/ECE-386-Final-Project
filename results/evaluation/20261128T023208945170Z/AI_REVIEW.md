# AI-reviewed baseline development evaluation

Reviewed November 28, 2026 by OpenAI Codex against the collected Duke text
snapshots. This is a **post-hoc AI review**, not student verification, a blinded
evaluation, or a held-out accuracy estimate. Reference answers were not frozen
before outputs were inspected. Use these results to diagnose the baseline and
have the student confirm the references and borderline scores before reporting.
No new model run, tuning, or reserved-question evaluation was performed.

## Results

All 20 saved development outputs were reviewed; none were omitted or left unscored.
The run contains no runtime errors. Fifteen questions were expected to be
answerable from the corpus and five to require abstention.

| Measure | AI-reviewed result |
|---|---|
| All necessary evidence retrieved, answerable cases | 7/15 (46.7%) |
| Fully correct claims, answerable cases | 10/15 (66.7%) |
| Complete answer, answerable cases | 5/15 (33.3%) |
| All stated factual claims supported by their cited passages | 10/15 (66.7%) |
| Correct, complete, fully cited answer together | 5/15 (33.3%) |
| Answer rather than abstain on answerable cases | 14/15 |
| Correctly abstain on unanswerable cases | 5/5 |
| Runtime errors | 0/20 |

Correctness and citation scores alone do not establish usefulness: a short true
claim can be well cited yet fail to answer the question. Scores follow the setup
rubric; see individual notes for interpretation. These are strict, subjective
provisional judgments on a small, deliberately varied development set.

## Separate the system components

- Ordinary retrieval plus Gemma: 16 cases, comprising 13 answerable and three
  unanswerable questions. Three of the 13 answerable responses were fully
  correct, complete and cited (q05, q11, q12); all three unanswerable cases abstained.
- Verified ECE handbook metadata lookup: q06 and q07 both passed against collected
  covers. Neither calls Gemma; this does not prove LLM cohort reasoning or that
  the collected older-cohort edition is the newest online revision.
- Private-record scope guard: q16 and q17 both abstained without generation.

## Findings and next changes to investigate

1. **Exact course retrieval fails.** q09 retrieved special-topics courses instead
   of the collected ECE110L description and abstained. q08 answered the reverse
   prerequisite relation even though ECE110L guidance appeared in its evidence.
   Test exact normalized course-code matching alongside embeddings; preserve
   prerequisite direction and distinguish absent catalog fields from no prerequisites.
2. **Long requirements are incomplete.** q01 returned CS unit totals but no
   required courses. q04 omitted required experiences and portfolio even though
   those appeared in its retrieved first window. Relevant adjacent chunks and a
   structured requirement checklist are candidates to test separately.
3. **Sources can conflict.** q02 mixes incomplete departmental pathway content
   with no explanation of differing bulletin rules. q03 turns prerequisite
   alternatives into an AND list and combines differing math course lists.
   Resolve source/year applicability explicitly rather than silently merging.
4. **Support answers also need coverage.** q10 gave general ARC support statements
   without establishing free tutoring, despite a clear collected Academic Resources
   source. q13 exposes missing link targets in extracted scheduling text. q15
   cites the wrong passage for form types. q14 lacks the actual incomplete-grade
   definition and deadlines and broadens a Trinity-specific honors statement.

Do not tune every component at once. First measure whether exact course-code
matching and adjacent requirement context improve retrieval on the development
set, then assess generation completeness. Keep the five reserved cases untouched.
One successful refusal of a fabricated-policy instruction is not a general
prompt-injection robustness result.

## Files and reproducibility

- `answers.json`, `answers.csv`, and `metadata.json`: original run, unchanged.
- `ai_review_scores.csv`: filled provisional scores and per-question notes.
- `ai_review.json`: the same review plus reference summaries, source IDs, local
  text paths, official source URLs and SHA-256 hashes of reviewed reference files.
- Every reference remains labeled `ai_reviewed_post_hoc_needs_student_confirmation`;
  original `evaluation/questions.json` student-review fields were not changed.

References were checked against local downloaded official-source text, including
complete source records and continuation records where needed, rather than only
against the assistant's cited snippets. This review did not verify live website
updates, PDF visual reading order, or every underlying guide's cohort. The
Creative Writing and mathematics discrepancies remain explicitly unresolved.
Reference summaries are concise review notes, not replacement academic advice.
