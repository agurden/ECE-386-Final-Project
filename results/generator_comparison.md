# Gemma 3 4B versus 12B: frozen-evidence development comparison

November 28, 2026. Implementation and post-hoc scoring by OpenAI Codex; reference
answers and judgments still need student confirmation. This is not a held-out
accuracy estimate or a claim about state-of-the-art performance.

## Decision

Keep **Gemma 3 4B as the default**. Gemma 3 12B improved some factual detail, but
strict full-answer success did not increase, and response duration was higher.
The downloaded 12B model is available with `models/gemma3-12b.json`; it is not
removed, and the smaller model is not overwritten.

## Controlled setup

Used `results/evaluation/retrieval-v4` as the baseline. The sixteen ordinary
generation cases were replayed with identical passage text and chunk IDs, the
same baseline prompt, temperature 0, seed 42, context 4096 and maximum output
1024. Only the generator package changed. All twenty saved evidence sets were
checked for equality. Four guard/handbook outputs were copied and labeled, not
rerun or attributed to the larger model. Reserved questions were not used.

The model names correspond to separate pretrained models, not an isolated causal
test of parameter count. Neither received project-specific fine-tuning. The
larger package was selected as a same-family capacity comparison, not because
it is the newest available Google model.

Official references checked during selection:
[Google's Gemma 3 model card](https://gemma.ai/models/gemma-3/) and
[Ollama's 12B package](https://ollama.com/library/gemma3:12b).

## Provisional AI-reviewed results

| Measure | Gemma 3 4B | Gemma 3 12B |
|---|---:|---:|
| Fully correct, complete and supported answers | 6/15 | 6/15 |
| All factual claims correct | 10/15 | 11/15 |
| Complete answer | 6/15 | 7/15 |
| Claims supported by their cited passages | 10/15 | 11/15 |
| Correct abstention on unanswerable cases | 5/5 | 5/5 |
| Runtime/format errors | 0/20 | 0/20 |
| Median Ollama response duration, sixteen ordinary cases | 2.466 s | 9.045 s |

All twenty cases were reviewed with no blank scores. Fifteen are answerable in
the full corpus; five require abstention. Retrieval evidence coverage remains
11/15 because the evidence is fixed. The full-success count includes two
deterministic handbook lookups. Ordinary generated full-answer success remains
4/13. Of the five abstentions, two are reused private-record guards and three
are newly generated responses from each model.

Timing uses each saved Ollama `total_duration`, not end-to-end retrieval time or
tokens per second. These are observed durations for different-length answers on
one laptop, not a controlled throughput benchmark. The 12B model was warmed
before replay; its separate load test took about 17.9 seconds, including 16.8
seconds loading. The medians should not be generalized to other hardware.

## Examples and limitations

- **Certificate requirements:** 12B now includes both 150/300-hour experiences,
  portfolio, deadline and application components. Strict completeness is still
  partial because it omits the explicit requirement that the proposed experiences
  be thematically related. This is a near-complete improvement, not counted as
  full success under the existing reference summary. A student should review
  whether this qualifier merits the strict penalty; no rubric was relaxed after
  seeing the model's response.
- **CS BS:** includes the missing course and elective count, but presents
  COMPSCI270 as mandatory without its paired math alternative and omits other
  qualifications. More detail does not resolve course-logic accuracy.
- **Mathematics minor:** still turns prerequisite alternatives into an AND list.
- **ECE230L:** still reverses the ECE331L prerequisite relationship despite
  the relevant ECE110L guidance elsewhere in the same retrieved evidence.
- **Free tutoring:** gives a direct, factually correct answer against the full
  reference corpus, but its cited passages do not establish that tutoring is
  free. That is an unsupported citation and is not a grounded full success.
- **Incomplete grading:** gives a supported consequence without prior misleading
  honors detail, but does not explain the actual incomplete-grade process.
- **Accommodations:** remains generic despite specific student-form evidence.

The measured gains are modest and the strict answer score is unchanged. This
does not establish that larger models never help. It shows that this package
change alone did not fix these failures on this small, repeatedly inspected set.
Preserving logical source structure and ensuring retrieval includes complete
supporting conditions are better targets for the next focused experiment.

## Local fit and model identity

The laptop has about 31.5 GiB system RAM and 8 GiB GPU memory. The 12B load test
succeeded; Ollama reported approximately 8.93 GB runtime allocation with 5.42 GB
on the GPU, using both GPU and system memory. About 8 GiB physical RAM remained
free after warm-up. This is a measured fit for this machine, not a universal
minimum hardware requirement.

| Installed package | Downloaded bytes | Digest |
|---|---:|---|
| `gemma3:4b` | 3,350,272,403 | `68ceab7e468a31c988b44d5a4984a0e21f58c4f7158c6ce29c1804babac38df7` |
| `gemma3:12b` | 8,164,039,732 | `b92b218582c521ba287f38f1d6057dcd3c6cbff036f13cac97b5d861f5e58ec3` |

Both installed packages report Q4_K_M quantization. Actual tag digests matter
because registry names can change. Environment and warm-up records are in
`results/generator_environment_before.json` and `results/gemma3-12b_environment.json`.
Ollama model weights live in its external cache, not the repository.

## Reproduce or try the larger model

```powershell
.\.venv\Scripts\python.exe src/answer.py "What are the requirements for the mathematics minor in the 2026-27 bulletin?" --config models/gemma3-12b.json
```

The frozen-evidence command is documented in `docs/generator_comparison.md`.
Outputs, configuration, prompt and baseline hashes, copied-case labels, filled
scores and reference/source notes are under
`results/evaluation/gemma3-12b-baseline-prompt/`. Original runs and student-review
fields are unchanged. All **40 software tests pass**; tests check mechanics, not
the truth of academic advice. AI code and review assistance are in ATTRIBUTION.md.
