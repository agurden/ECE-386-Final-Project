# Retrieval and context development comparison

November 28, 2026. OpenAI Codex implementation and post-hoc AI review; student
confirmation remains pending. These are development examples used to guide
changes, not held-out accuracy or independent human judgments.

## What changed

1. Exact normalized course identifiers in headings take priority over cosine
   similarity (ECE230L and ECE 230L match; ECE230L9 does not).
2. Requirement questions prioritize exactly named bulletin program headings.
   Matched course/program windows are bundled in original order, including
   compatible continuation pages. Known cohort conflicts remain excluded.
3. Bundles retain all contributing chunk IDs and PDF pages. Context is bounded
   to 1,100 words per expanded bundle and 1,700 words overall; skipped windows
   set an incomplete-context flag. Ordinary semantic queries retain their
   multiple windows from the same source.
4. Gemma's output allowance increased from 384 to 1,024 tokens after a long
   requirements response hit the initial limit. Context window remains 4,096.

MiniLM and Gemma weights are unchanged, with no fine-tuning or re-embedding.
Baseline and final metadata confirm identical source-inventory, chunk-file and
embedding-index hashes. The question set is unchanged and reserved cases were
not run. Because both evidence length and output allowance changed, this is a
system comparison, not an isolated fixed-budget retrieval experiment.

## Before and after

| AI-reviewed measure | Original baseline | Final corrected run |
|---|---:|---:|
| All essential evidence retrieved, answerable questions | 7/15 | 11/15 |
| All claims correct, answerable questions | 10/15 | 10/15 |
| Complete answer, answerable questions | 5/15 | 6/15 |
| All claims supported by their cited passages | 10/15 | 10/15 |
| Correct, complete and supported together | 5/15 | 6/15 |
| Correct abstention, unanswerable questions | 5/5 | 5/5 |
| Runtime/incomplete-generation errors | 0/20 | 0/20 |

All 20 final outputs were reviewed, with no blank scores. The same provisional
reference summaries and rubric were used; references were not student-verified
or frozen before the original answers were inspected. Correct facts and valid
citations alone are insufficient when the response misses the actual question.

The full-success count includes two deterministic ECE handbook lookups. Ordinary
RAG improved from 3/13 to 4/13 on answerable questions; the three model-handled
unanswerable questions all abstained in both runs. Two additional abstentions
come from the private-record code guard rather than Gemma.

## What the examples show

- **ECE110L:** retrieved the exact description rather than unrelated special-topic
  courses; now answers the topics question instead of falsely abstaining.
- **CS BS:** retrieves all eight program windows across two pages (675 words).
  Answer now attempts course requirements, but garbles math alternatives, omits
  COMPSCI330 and understates electives. Baseline gave only true unit totals; the
  richer new answer is less reliable on individual claims. This is a regression
  in correctness for this question despite better retrieval.
- **Creative Writing minor:** full bulletin requirements now present. Still mixes
  departmental pathways with bulletin rules and omits restrictions; applicability
  conflict remains unresolved.
- **I&E certificate:** full section now present, including required experiences
  and portfolio. Generated answer still omits them. This is a generation failure
  after retrieval has supplied the evidence.
- **ECE230L:** exact description ranks first but does not list a prerequisite.
  Model still reverses a separate ECE331L prerequisite statement. Better evidence
  ordering does not guarantee relationship reasoning.
- **Writing appointments:** final response completes and preserves the official
  page citation, but extraction still loses the direct scheduling hyperlink.
- **Incomplete grades/free tutoring:** general semantic retrieval remains weak;
  this change did not fix those questions.

The next generation-focused experiment should ask for an organized checklist of
all explicit requirements, preserve AND/OR logic and prerequisite direction, and
acknowledge conflicting or incomplete evidence. Test that separately instead of
claiming the retrieval changes solved academic advising.

## Saved evidence and verification

- Baseline: `evaluation/20261128T023208945170Z/answers.json` and its AI review.
- Final: `evaluation/retrieval-v4/answers.json`, `metadata.json`,
  `ai_review.json`, and `ai_review_scores.csv`.
- Intermediate `retrieval-v2` retained its original 384-token cap and had two
  incomplete-generation failures. `retrieval-v3` used 1,024 tokens but exposed
  overly broad deduplication; it dropped a useful accommodation-source window
  and had one incomplete-generation failure. Both are preserved rather than
  relabeled. Final deduplication applies only to expanded bundles.
- All **38 automated software tests passed**, including exact-code boundaries,
  ordered multi-page provenance, bounded expansion, degree separation and ordinary
  same-source windows. Software tests do not establish factual answer accuracy.
- Code, configuration and reviews are documented in ATTRIBUTION.md. Original
  run outputs and student-review fields remain unchanged.
