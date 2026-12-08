# Local generator comparison protocol

Compare quantized `gemma3:12b` with the installed `gemma3:4b` on the saved
development evidence. This tests model capacity within the Gemma 3 family, not
whether a model is state of the art. Google's model card reports general benchmark
differences between sizes; project-specific quality must be measured here.

Official references checked November 28, 2026:

- [Gemma 3 model card](https://gemma.ai/models/gemma-3/)
- [Ollama Gemma 3 12B package](https://ollama.com/library/gemma3:12b)

The Ollama package lists about 8.2 GB and Q4_K_M quantization. Memory needed to
run it also includes context and runtime allocations. The development laptop has
about 31.5 GiB RAM and 8 GiB GPU memory; actual free memory and CPU/GPU placement
must be checked. Larger weights can trade latency and memory for answer quality.
No improvement is assumed from parameter count alone.

## Controlled replay

Keep baseline prompt, frozen passages, temperature 0, seed 42, context 4096 and
maximum output 1024 unchanged. Change only the generator package name. Record
the installed model digest and quantization so moving Ollama tags are traceable.

```powershell
ollama pull gemma3:12b
.\.venv\Scripts\python.exe src/evaluate_prompt.py --baseline results/evaluation/retrieval-v4 --prompt models/prompts/baseline.txt --model gemma3:12b --output-dir results/evaluation/gemma3-12b-baseline-prompt
```

The replay regenerates sixteen ordinary cases. Four deterministic guard/handbook
outputs are copied and labeled; they do not demonstrate model quality. Errors
retain their passages and stay in denominators. Do not use the five reserved
questions to select this model. Compare citations, completeness, relationship
logic and abstention using the same provisional reference summaries. Results
remain post-hoc AI review pending student confirmation.

The default application is unchanged during the experiment. The larger model has
a separate opt-in configuration:

```powershell
.\.venv\Scripts\python.exe src/answer.py "What are the requirements for the mathematics minor in the 2026-27 bulletin?" --config models/gemma3-12b.json
```

No index rebuild, hosted API key, or fine-tuning is required. Model weights are
downloaded separately into Ollama's cache and are not included in the repository.
