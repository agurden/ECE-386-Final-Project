# Retrieval hyperparameter tuning results

December 4, 2026. This is a controlled development/validation sweep with
**provisional OpenAI Codex source-based review**, not independently verified
student grading or held-out accuracy. Student confirmation of reference answers
and judgments remains necessary. The five reserved questions are unused.

## Decision and comparison

Retain **retrieval_top_k = 3**. It wins the selection rule recorded before the
sweep: require correct abstention on all three unanswerable cases, maximize full
answer success, then mean per-case quality, fewer errors, and smaller k.
The default config now records 3 explicitly, preserving its previous behavior.
No improvement over the old default is claimed.

| Requested top-k | Full answers / 13 answerable | Mean quality / 16 cases | Correct abstentions | Errors / 16 | Median request duration |
|---|---:|---:|---:|---:|---:|
| **3** | **4/13 (30.8%)** | **0.729** | 3/3 | 0/16 | 2.140 s |
| 5 | 3/13 (23.1%) | 0.615 | 3/3 | 0/16 | 1.848 s |
| 8 | 2/13 (15.4%) | 0.552 | 3/3 | 2/16 | 2.500 s |

Full success requires correctness, completeness and citation support each equal
to 2 under the existing rubric. Mean quality averages the three 0-2 dimensions
divided by six on answerable cases, and 0/1 correct abstention on unanswerable
cases. Errors and false abstentions on answerable questions get zero quality.
Failures stay in denominators. Full success is the primary selection criterion.

The shorter k=5 median partly reflects shorter responses and abstentions; more
input does not imply greater observed duration on every case. Times measure
generation requests, excluding retrieval startup, not tokens/second or controlled
hardware throughput. Selecting the existing value is a legitimate tuning result.

## Controls

- Sixteen preselected existing development questions: thirteen answerable and
  three unanswerable. Four deterministic guard/handbook cases are excluded.
- Forty-eight fresh generation attempts, all with distinct model-input hashes.
  Requested k exactly matched actual bundle count on every case; the fixed
  1700-word cap did not collapse these configurations to identical inputs.
- Same 17,473-chunk index, MiniLM, entity-priority ranking, prompt, Gemma 3 4B,
  temperature 0, seed 42, context 4096 and output cap 1024. Query scores were
  computed once per question and reused. Configuration order rotated.
- Metadata hashes the plan, dataset, model config, index, chunks and code. Prior
  provisional reference notes were saved before the sweep. The actual run script
  is snapshotted; the later scoring code and filled review have separate hashes.
- Completed generations log prompt/output token counts. Failed generations retain
  their evidence and error messages; token counts are unavailable on that path.
  Recorded prompt lengths range from 868 to 2,738 tokens; the largest evidence
  bundle set contains 1,091 words, within the fixed context/evidence budgets.

Final software verification passed all 66 tests, including top-k configuration
precedence and rejection of incomplete reviews. Frozen-input hashes, original
run-script snapshot, scoring-code hash and reviewed-score hash were checked and
match. These checks establish experiment/software consistency, not factual answer
accuracy.

## Findings

More context did not resolve CS alternatives or Creative Writing source conflicts.
The k=8 Creative Writing answer misstated pathway counts, and the CS answer added
optional distinction material. Larger k sometimes caused false abstentions on
math, prerequisites and writing appointments. k=5/k=8 ECE110L answers omitted the
design component present at k=3; k=8 presentation support omitted the access route.

Some details improved: k=5 cited the student accommodation form to the correct
passage. That did not outweigh other omissions. k=8 had two unfinished-generation
errors (tutoring/incomplete grading), retained as failures. These observations are
consistent with distraction/conflicting evidence, not proof of an internal model
mechanism. Completeness judgments are strict and subjective; these small,
previously inspected cases cannot establish a universal optimal k.

## Artifacts and use

`results/evaluation/retrieval-tuning/` contains the metadata, 48 complete outputs
and passages, original blank `scores.csv`, `ai_reviewed_scores.csv`, reference
notes, `summary.json` and `run_script_snapshot.py` (audit snapshot, not executable
entry point). The summarizer requires a complete grid and attributed review; it
does not automatically judge factual truth. No default is changed by the runner.

Normal app use is unchanged. `answer.py --top-k 5` overrides the config's selected
value; `evaluate.py` has the same precedence. See `docs/retrieval_tuning.md` for
rerun/review commands. The rubric menu replaces modular-code credit with this
tuning candidate; it does not guarantee five points or double-count the work.
No fine-tuning, rules-engine expansion, UI or multi-turn implementation occurred.
