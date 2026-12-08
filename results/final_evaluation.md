# Final selected-configuration evaluation

December 6, 2026. Original scoring by OpenAI Codex. On December 7, Abigail
reported reviewing the evaluation; she requested no score changes. These
remain AI-assisted source-based judgments, not independently student-scored
gold labels or a population accuracy estimate. The original run, references,
review and summary files are preserved; see `student_review_20261207.json`
for the later student-review status.

## Frozen system and protocol

The tested system uses local Gemma 3 12B, the selected source-faithful prompt,
MiniLM/BM25 retrieval, at most three evidence bundles, optional complete-overview
selection and verified source-list formatting. No source corpus, index, model
weights or runtime behavior changed for this check. Explanatory code comments
were added; `documentation_behavior_check.json` confirms identical Python ASTs.

Five previously unused reserved questions were run once after configuration
selection. Expected facts were checked against saved Duke source files before
generation and frozen in `evaluation/final_reserved_references.json`. The
pre-run `final_evaluation_manifest.json` records their source/code/config hashes.
Reference answers were never included in the model input. No tuning followed
these outputs; using their failures for a future revision would make these cases
development data rather than a fresh final check.

There were four answerable questions and one unanswerable live-data question.
All five called the ordinary RAG/Gemma path; no private-record guard or handbook
lookup is credited in these figures. The original blank human score sheet is
retained alongside the attributed AI review.

## Metric definitions and results

For an answerable case, each dimension receives 0 (missing/materially wrong),
1 (partial), or 2 (fully meets the criterion). A metric's numerator counts cases
with score 2. Errors remain in answer-quality denominators with zero scores;
missing retrieval records would be disclosed separately, not treated as success.

| Metric | Criterion | Result |
|---|---|---:|
| Complete retrieval coverage | All essential reference facts are present in the supplied evidence | 3/4 (75%) |
| All claims correct | No material factual or applicability error in the answer | 3/4 (75%) |
| Complete answer | All essential requested reference facts are included | 3/4 (75%) |
| Supported citations | Substantive requirement/service claims are supported by cited passages with appropriate scope | 3/4 (75%) |
| Strict full-answer success | Correctness, completeness and citation scores are all 2 | 2/4 (50%) |
| Correct abstention | Insufficient evidence on the expected-unanswerable question | 1/1 |
| Runtime errors | Failed calls out of all questions | 0/5 |

These fractions describe five particular examples. In particular, 1/1 abstention
is not evidence of universal refusal reliability, and 2/4 is not a precise
estimate of accuracy across Duke questions. No train/validation/test training
claim is made for this inference-only project.

## Per-case review

| Case | Retrieval / correctness / completeness / citations | Observation |
|---|---|---|
| q21 Psychology BS | 2 / 2 / 2 / 2 | Includes the mandatory BS courses, distributions, supporting sciences and restrictions, supported by the bulletin passage. The generic entry-year caution is treated as a scope warning rather than an assertion of a specific changed rule; this judgment is open to student review. |
| q22 Classical Civilization Minor | 2 / 1 / 2 / 1 | Core bulletin facts are present. Extra language-course rules come from an unverified 2021 checklist, and lower-level checklist slots are summarized ambiguously. The partial score concerns current applicability/scope, not a claim that the old rule was disproved. |
| q23 Markets and Management certificate | 1 / 2 / 1 / 2 | Correct course groups, department limit and overlap limit. Enrollment steps and senior eligibility from the earlier Program Enrollment section are not retrieved or answered. |
| q24 ARC time-management/study help | 2 / 2 / 2 / 2 | Correctly identifies one-on-one professional learning consultations and academic-skills support. Booking details were optional for the question asked. |
| q25 Live writing appointment | NA / NA / NA / NA | Correct generated abstention; snapshots cannot establish tomorrow's opening. |

The complete notes are in
`evaluation/final-reserved-20261206/ai_review.json` and `ai_reviewed_scores.csv`.
`src/summarize_evaluation.py` recomputes counts from those explicit judgments;
it does not automatically decide factual correctness. Subjective score changes
should identify the reviewer and preserve the earlier review.

## Timing

| Question | End-to-end seconds |
|---|---:|
| q21, first request including retrieval setup | 179.304 |
| q22 | 36.189 |
| q23 | 23.978 |
| q24 | 11.908 |
| q25 | 11.340 |

Median across all five requests was **23.978 seconds**; range was
11.340–179.304 seconds. The median of the four requests after the first was
17.943 seconds. These are observed laptop timings, not controlled throughput or
guarantees. Ollama generation duration is stored separately from total request
time and excludes some Python/retrieval work.

The earlier selected-profile ECE follow-up took 73.4 seconds including rewriting;
tutoring signup/eligibility took about 18.0 and 13.9 seconds. Different questions,
response lengths, startup state and workloads mean these are not interchangeable
benchmarks or evidence that every 12B request is faster/slower by a fixed factor.

## Relation to earlier experiments

- **Top-k validation:** k=3/5/8 on sixteen development cases retained k=3 with
  4/13, 3/13 and 2/13 strict full answers. This used an earlier corpus/ranking
  pipeline; it does not establish an optimal k for the final profile.
- **Prompt comparison:** baseline plus two designs had unchanged 6/15 strict
  system full answers, with introduced regressions. Those results include
  deterministic lookups; generated-only success was 4/13.
- **Model-only comparison:** 4B versus 12B kept identical evidence/prompt and
  also stayed at 6/15 system full answers; median ordinary-generation durations
  were 2.466 and 9.045 seconds. It did not justify a model-only quality claim.
- **Selected ECE profile:** later context, list formatting, prompt and generator
  changes together covered the requested ECE categories in inspected development
  dialogues and web turns. Those examples were used during development and are
  reported separately, not merged into this reserved-set denominator.

Sources: `retrieval_tuning.md`, `answer_instruction_comparison.md`,
`generator_comparison.md`, and `ece_overview_check.md` in this directory.

The result supports a useful, bounded student-assistance demonstration while
showing remaining applicability and context-completeness failures. It does not
support claiming a reliable personal degree-audit service or an overall accuracy
gain from model size alone.
