# Setup

Run commands from the project root. Tested development platform: Windows, Python 3.14.2, 31.5 GiB RAM, NVIDIA RTX 4060 Laptop GPU with 8 GiB VRAM. Other hardware has not been validated yet. Downloads require internet access; local inference requires no hosted API key.

## 1. Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

`requirements-lock.txt` records tested Windows dependency versions. Use it instead for that exact dependency set. Select `.venv` in VS Code. Ingestion uses a fast tokenizer for token-budget fitting; retrieval uses Sentence Transformers; HTML/PDF collection uses Beautiful Soup, pypdf, and PyMuPDF. Generation uses the standard-library HTTP client to call local Ollama.

## 2. Local model runner

Install [Ollama for Windows](https://ollama.com/download/windows), or use:

```powershell
winget install --id Ollama.Ollama --exact
```

Open a new terminal after installation if `ollama` is not found. Start the installed Ollama application, or run `ollama serve` in another terminal if the background service is not already running. Do not start a second server if port 11434 is already occupied by Ollama.

```powershell
ollama pull gemma3:12b
ollama list
```

The default 12B model is approximately 8 GB on disk, in addition to the runner, Python dependencies, and embedding-model cache. It is already installed on the development machine from the earlier model comparison. The earlier 4B baseline is approximately 3.4 GB and can be selected with `--config models/gemma3-4b.json` after `ollama pull gemma3:4b`. The Windows runner itself needs several GB. Runtime memory exceeds model file size and depends on context length. Consult [Ollama's Windows instructions](https://docs.ollama.com/windows). Gemma is subject to [Google's Gemma terms](https://ai.google.dev/gemma/terms).

The December 5 default adds source-list formatting and primary degree-overview
selection with the larger pretrained model. Degree answers are slower: a tested
ECE follow-up took about 73 seconds including rewriting/retrieval. This is a
targeted development improvement, not a guarantee of overall accuracy. See
[context preparation](docs/context_layout.md) and the saved evaluation results.

## 3. Prepare retrieval

Saved sources include the full 2026-27 bulletin content, curated support/planning pages, verified ECE documents, and additional discovered departmental guides. Review `docs/source_inventory.md` and `docs/program_coverage.md`. The full corpus requires more initial indexing time and disk space than the original prototype; generated indexes are ignored by Git.

```powershell
.\.venv\Scripts\python.exe src/ingest.py
.\.venv\Scripts\python.exe src/retrieve.py build
```

The first retrieval build downloads MiniLM weights. Rebuild whenever chunks change. The 13,901-chunk intermediate full-catalog build took roughly seven minutes on the development CPU; subsequent additions can reuse unchanged vectors. Reuse assumes the same weights for a model identifier; use `src/retrieve.py build --fresh` when changing weights under the same identifier. No model training is performed.

Source refresh commands (optional; not required to query the saved corpus):

```powershell
.\.venv\Scripts\python.exe src/collect_catalog.py
.\.venv\Scripts\python.exe src/collect_resources.py
.\.venv\Scripts\python.exe src/collect_departmental.py
.\.venv\Scripts\python.exe src/audit_coverage.py
.\.venv\Scripts\python.exe src/collect_program_guides.py
.\.venv\Scripts\python.exe src/audit_coverage.py
```

Review new editions/cohorts and collection failures before rebuilding chunks/indexes. The discovery pass is bounded, not proof that every program resource was found. The earlier `collect_bulletin.py` selected-section collector is a historical utility; use `collect_catalog.py` for the expanded corpus. The PDF is already saved under `data/raw/`; on a fresh source-only setup without it, the historical collector can download it before full extraction.

The detailed ARC signup instructions have a separate targeted refresh command
(the saved copy is already indexed):

```powershell
.\.venv\Scripts\python.exe src/collect_resources.py --seeds data/tutoring_signup_seeds.json --report docs/tutoring_signup_snapshot.json --keep-links
```

Re-run ingestion and indexing after a refresh. This preserves the signup links as
evidence and keeps the separate Study Connect signup section out of tutoring
instructions; no form is submitted and no group availability is checked.

## 4. Ask one question

The latest collection also covers career advising, food support, IT, housing,
transportation, student organizations and library services. Source links and the
explicit refresh commands are in [campus resources](docs/campus_resources.md).

```powershell
.\.venv\Scripts\python.exe src/answer.py "Where can I get free tutoring?"
.\.venv\Scripts\python.exe src/answer.py "What does ECE 230L cover?"
.\.venv\Scripts\python.exe src/answer.py "What is my current GPA?"
```

The private-GPA question lacks evidence and should produce an insufficient-evidence response. Unlike the initial corpus, the expanded corpus contains S/U grading rules; the old grading-deadline example is no longer a missing-evidence test. These are behaviors to evaluate, not guarantees from the prompt.

For a terminal conversation with recent question history:

```powershell
.\.venv\Scripts\python.exe src/chat.py
```

Ask a question, then a follow-up. `/history` displays recent turns, `/clear`
resets the conversation, and `/exit` quits. The terminal shows rewritten queries
when they differ from your input. History stays in memory and is limited to three
turns; previous assistant answers are not used as source evidence. Follow-up
rewriting adds a local Gemma inference call. See [conversation design](docs/conversation.md)
for budgets, limitations and separate conversational checks.

MiniLM and the retrieval index load on first use and are reused for later turns
in that process. `Loading weights` should appear on the first retrieval, then
again only if retrieval files change or the process restarts. `/clear` retains
these resources while clearing conversation history. This does not cache answers
or eliminate Gemma startup/generation time. No index rebuild is needed just for
this performance update; exit and restart an already running chat to load the code.

Use `--output results/my_run.json` to save the answer, citations, retrieved chunk IDs, model name, and timings. `models/gemma3.json` records the local endpoint and generation settings: temperature 0, seed 42, a 4096-token context, at most 1024 output tokens, and a 600-second request timeout. The first-ever model load/warm-up exceeded three minutes on the development machine; later initial small-corpus runs took 17-30 seconds. See `results/gemma_smoke_check.md` for those historical timings. A fixed seed does not guarantee bit-for-bit reproducibility across software or hardware changes.

The historical model-size experiment and frozen-evidence comparison are in [the generator comparison protocol](docs/generator_comparison.md). Its `models/gemma3-12b.json` uses baseline context/prompt settings, distinct from the selected 12B overview profile. The earlier 4B baseline remains available as `models/gemma3-4b.json`; download the corresponding Ollama model if it is not installed.

The default (`models/gemma3.json`, also saved as `models/gemma3-overview.json`) uses ordinary RAG: MiniLM/BM25 evidence retrieval, optional complete degree-overview selection and verified source-list formatting, then Gemma 3 12B generation. `models/gemma3-4b.json` preserves the preceding 4B default, and `models/gemma3-rag.json` is an older 4B ordinary-RAG control. Optional experiments remain available: `models/gemma3-structured.json` renders the bounded source cards and `models/gemma3-structured-rag.json` generates over structured evidence. No embedding-index rebuild is needed for the overview profile. See [context preparation](docs/context_layout.md) and [the rubric review](docs/rubric_alignment.md).

For model-generated answers, questions and retrieved text are sent to `127.0.0.1:11434`, the local Ollama endpoint. Source-card rendering makes no model request. No inference is sent to a hosted provider by this code. Downloaded model loaders may still check remote repositories for files. Do not expose the local endpoint to the network for this prototype.

## 5. Open the web interface

With dependencies installed and Ollama running:

```powershell
.\.venv\Scripts\python.exe src/web.py
```

Open [Bluebook at localhost](http://127.0.0.1:8000). The server stays running in
that terminal; Ctrl+C stops a foreground server. If the page already opens, use
the existing server. `--port 8001` selects another local port. The [web guide](docs/web_interface.md)
explains source cards, isolated conversations, tests and local deployment limits.
This uses the existing index/model; a UI-only update does not require reindexing.

## 6. Run checks

The selected retrieval setting is `retrieval_top_k: 3` in `models/gemma3.json`.
Current retrieval fuses BM25 keyword ranks with MiniLM similarity ranks, retaining
exact-course/cohort safeguards; see [retrieval design](docs/retrieval.md). The
earlier top-k sweep used the preceding ranking and does not establish the best
top-k for this updated pipeline.
Use `--top-k N` to override it for inspection. The controlled tuning protocol and
review commands are in [retrieval tuning](docs/retrieval_tuning.md); reserved
questions must not be used to choose settings.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Tests validate pipeline safeguards with synthetic fixtures. Real-model examples and manual citation inspection are also needed. Citation-number validation checks existence, not whether a source entails a claim. Runtime or malformed-model-output errors are reported as errors rather than misrepresented as missing evidence.

Explicit ECE handbook-selection questions with a matriculation term retain the earlier verified source-metadata lookup, not Gemma generation. Actual personal-record questions caught by the scope guard return insufficient evidence before retrieval. Other default questions use retrieval/Gemma; structured rule rendering requires its explicit optional config. General cohort filtering only excludes known explicit conflicts; unverified guides still need review. See `results/catalog_resource_check.md` for historical failures/fixes and `results/rule_rendering.md` for the optional rendered experiment's limits.
