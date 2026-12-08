# Retrieval hyperparameter tuning

The recorded sweep predates the later tutoring-source repair and BM25/dense hybrid
ranking. Its results apply to its saved code/corpus hashes. Running these commands
now creates a new experiment with the current pipeline; top-k 3 is carried forward
and has not been reselected for the revised ranking. See `docs/retrieval.md`.

This experiment is a candidate for the rubric's 5-point systematic tuning item,
replacing the 3-point modular-code item in the planned ML selections. Software
remains modular; the change concerns what evidence we prioritize in the fifteen
allowed claims. Course staff decide eligibility and overlap; points are not automatic.

## Question and predeclared method

Does retrieving more evidence improve the generated answers enough to justify
the additional context and latency? Compare **top-k = 3, 5, 8**.

The protocol is frozen in `evaluation/retrieval_tuning_plan.json`. Sixteen existing
development questions are used as validation cases: thirteen answerable and three
expected abstentions. Four deterministic private-record/handbook cases are excluded.
The five reserved final questions are not evaluated or used for selection.
These validation questions were already inspected during development: this is
not unseen final performance, and existing AI reference notes need student review.

Keep the current corpus/index, MiniLM, entity-priority reranker, 1700-word evidence
budget, baseline prompt, Gemma 3 4B, temperature 0, seed 42, context 4096 and
output limit 1024 fixed. The only varied setting is requested passage count.
top-k counts existing evidence bundles, not always individual embedding windows.
Record actual counts and message hashes: the budget can make two requested
settings return fewer or identical passages. Do not assume more requested context
means more useful evidence. All prompts/results/passages are saved; generation
errors stay in denominators. Order rotates across questions to reduce warm-cache
bias. Timing remains an observed laptop measurement, not a throughput benchmark.

## Run

```powershell
.\.venv\Scripts\python.exe src/tune_retrieval.py run --run-dir results/evaluation/my-retrieval-tuning
```

Use a new folder. The runner loads the index/model once, computes the same query
scores for each question, and selects evidence for all three settings. It makes
real model requests for each setting even if inputs coincide and records that
coincidence. No formatter, cached model answer, or deterministic source lookup is
counted as generation. Snapshot hashes record data, prompt-containing code, config
and protocol. The actual run script is also snapshotted for the recorded experiment.

## Review and selection

`scores.csv` is blank for subjective fields. Use the existing evaluation rubric:
correctness/completeness/citations each 0, 1 or 2 on answerable questions;
behavior 0 or 1 for answer-versus-abstain. Expected abstentions use `NA` for the
three quality scores. Errors and false abstentions on answerable questions get
zero quality points. Include reviewer and explanations. Do not infer semantic
correctness from valid numeric citation IDs.

```powershell
.\.venv\Scripts\python.exe src/tune_retrieval.py summarize --run-dir results/evaluation/my-retrieval-tuning --scores results/evaluation/my-retrieval-tuning/reviewed_scores.csv
```

The summarizer refuses an incomplete grid, missing/duplicate review rows,
unattributed scores, and successful scores for failures. The predeclared choice:

1. A candidate must correctly abstain on all three unanswerable cases.
2. Maximize fully correct, complete and cited answers on thirteen answerable cases.
3. Break ties by mean per-case quality: sum of the three quality scores / 6 for
   answerable cases, and correct-abstention indicator for unanswerable cases.
4. Then prefer fewer errors, then smaller k. Latency is reported separately.

No default is changed automatically by running or summarizing. A provisional
AI-reviewed choice must be labeled accordingly; student reference confirmation
is still required. Keeping the original k if it wins is a legitimate tuning result,
not an unsuccessful experiment to hide. Results should not be used to claim
improvement if none occurred.

`answer.py --top-k N` overrides the config's optional `retrieval_top_k`; otherwise
the fallback is 3. `evaluate.py` follows the same precedence. Do not tune on the
reserved set after selecting a configuration.
