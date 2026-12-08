# Model configurations

The deployed default is **Google Gemma 3 12B**, served locally by Ollama, with
**sentence-transformers/all-MiniLM-L6-v2** embeddings on CPU. Both are pretrained
and frozen; this project performs inference, not training or fine-tuning.

| File | Role |
|---|---|
| `gemma3.json` | Selected default: 12B, degree-overview context and source-list layout |
| `gemma3-overview.json` | Explicit copy of the selected profile |
| `gemma3-4b.json` | Preserved original ordinary-RAG 4B baseline |
| `gemma3-12b.json` | Historical model-size control with baseline context/prompt |
| `gemma3-rag.json` | Historical ordinary-RAG 4B profile |
| `gemma3-structured.json` | Optional deterministic source-rendering comparison |
| `gemma3-structured-rag.json` | Optional generation over structured evidence |
| `prompts/` | Saved prompt-comparison candidates |

See [SETUP](../SETUP.md) for downloads and configuration selection, and the
[model explanation](../docs/model_explanation.md) for mechanisms and inference
settings. Weights are downloaded to tool caches outside this repository.
The initial 4B choice prioritized laptop feasibility and the student's preference
for Google's models. The selected 12B profile gave satisfactory targeted ECE
demo answers; it does not establish state-of-the-art or broad accuracy.

References: [MiniLM model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2),
[Gemma 3 packages](https://ollama.com/library/gemma3),
[Gemma terms](https://ai.google.dev/gemma/terms).
AI-assisted configuration and documentation: see [ATTRIBUTION](../ATTRIBUTION.md).


All seven JSON configurations and the three saved prompt texts are AI-assisted;
see the file index in [ATTRIBUTION](../ATTRIBUTION.md). JSON has no comment
syntax, and frozen prompt text is kept unchanged so attribution does not alter
model behavior or historical comparisons.
