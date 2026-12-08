# Grounded answer instructions

The local Gemma prompt in `src/answer.py` turns retrieved passages into a cited
answer. This is prompt engineering with a pretrained model, not fine-tuning.

**December 5 default:** `models/gemma3.json` now selects Gemma 3 12B and supplies a
source-faithful overview prompt via the existing `system_prompt` configuration
override. It uses verified source-list formatting and optional primary degree
overview context; see `docs/context_layout.md`. The short prompt was selected
with the combined context/model profile in targeted development checks, not a
new fixed-context test of the original November evaluation set. The unchanged
`SYSTEM` constant remains the baseline for `models/gemma3-4b.json`.

**Historical November default:** the previous baseline prompt was restored after the two
candidate revisions failed to improve full-answer success and introduced
regressions. See `results/answer_instruction_comparison.md`. The rules below
describe the tested candidates, not guarantees or newly deployed safeguards.

The November 28 instruction experiment keeps retrieval, corpus, MiniLM, Gemma
weights, temperature, context size and output allowance fixed against the
`retrieval-v4` run. Only the system instructions change. Evaluation uses the same
20 development questions, not the five reserved questions.

For broad requirements questions, the candidate prompts ask for a compact checklist covering
the relevant prerequisites, courses, electives, experiences, restrictions and
deadlines. It explicitly distinguishes a credential from the whole degree and
excludes unrelated honors or thesis requirements. Narrow questions should receive
direct answers rather than a large checklist.

Rules require preservation of grouped AND/OR alternatives and prerequisite
direction. A flattened PDF list is not enough to infer its logical grouping.
For a question naming a bulletin year, that matching source anchors the answer;
conflicting departmental rules must not be silently merged. Partial evidence
should produce a labeled partial answer, while missing evidence for the core
question or an unresolvable applicability conflict should cause abstention.

These are instructions, not verified guarantees. The existing JSON/citation
validator checks structure and numeric source IDs, not factual entailment,
completeness or course logic. Inspect actual outputs and citations to judge the
experiment. Keep runtime errors, false abstentions and regressions in the results.

`src/evaluate_prompt.py` replays only development evidence saved by an earlier
run, avoiding repeated retrieval and guaranteeing identical passages. It calls
Gemma for ordinary cases, preserves passages if generation fails, and labels
reused deterministic guard/handbook results. Prompt text can be overridden for a
trial using the config's `system_prompt` string; the default application continues
to use the restored `SYSTEM` value. Candidate prompt files are under `models/prompts/`.
