# Duke Undergraduate Academic Assistant

Bluebook helps Duke undergraduates find academic-policy and support information
in downloaded official sources. It retrieves evidence, generates cited answers,
and acknowledges when that evidence is insufficient.

## What it Does

A text-based Duke undergraduate assistant that retrieves downloaded official Duke evidence with MiniLM and uses local Gemma 3 to generate cited answers or acknowledge insufficient evidence. The December 5 default uses Gemma 3 12B with source-list preservation and complete degree-overview context; the earlier 4B baseline is available with `--config models/gemma3-4b.json`. See the [context preparation explanation](docs/context_layout.md). The default uses ordinary RAG; the structured rule formatter is an optional experiment. Existing private-record safeguards and verified handbook-selection lookups remain explicitly separate. The corpus includes the full 2026-27 undergraduate bulletin, academic-support resources, and departmental planning materials discovered across 156 detected program codes. Collection does not establish that every guide is complete, current, or applicable to every entry year; see the [program coverage table](docs/program_coverage.md). Terminal chat and the Bluebook local web interface share bounded session history and follow-up question rewriting. Models are pretrained and are not fine-tuned.

## Quick Start

Follow [SETUP.md](SETUP.md) to install dependencies and Ollama, download `gemma3:12b` (already installed on the development machine), and build the retrieval index. With setup complete and Ollama running:

```powershell
.\.venv\Scripts\python.exe src/answer.py "Where can I get free tutoring?"
```

Generation connects to Ollama on your computer, without a hosted API key. Model downloads require internet access.

For **Bluebook**, the browser interface:

```powershell
.\.venv\Scripts\python.exe src/web.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The [web guide](docs/web_interface.md)
explains source cards, conversation reset, setup and current deployment limits.

For a conversation, run:

```powershell
.\.venv\Scripts\python.exe src/chat.py
```

Use `/history`, `/clear`, and `/exit`. Follow-ups use recent questions to form a
standalone retrieval question; every answer still needs fresh source evidence.
See [conversation design and limits](docs/conversation.md).
Retrieval resources load on first use and are reused across chat turns; changing
the index/chunk files triggers reloading. Questions and generated answers are
still computed afresh.
The [conversation checks](results/conversation_check.md) record successful subject
resolution alongside remaining incomplete/unsupported answers; history does not
establish factual correctness.

## Video Links

- Demo (3-5 minutes): not recorded yet.
- Technical walkthrough (5-10 minutes): not recorded yet.

## Evaluation

The [final reserved-case check](results/final_evaluation.md) used the frozen
selected configuration on five previously unused questions. Scores below are
**AI-assisted source-based reviews**, pending student confirmation, not an
estimate of accuracy across all Duke questions.

| Metric | Result |
|---|---:|
| Complete retrieval evidence | 3/4 answerable cases |
| All claims correct | 3/4 answerable cases |
| Complete answers | 3/4 answerable cases |
| Supported citations | 3/4 answerable cases |
| Correct, complete and supported together | 2/4 answerable cases |
| Correct abstention on live appointment availability | 1/1 unanswerable case |
| Runtime errors | 0/5 cases |

Median end-to-end time was 23.978 seconds; the first request, including retrieval
setup, took 179.304 seconds. No tuning followed these reserved outputs. The
report defines denominators, explains partial scores and separates these results
from development demonstrations and deterministic safeguards. Software checks
now pass **109 tests**; that count is not an answer-quality score.

The later [ECE overview check](results/ece_overview_check.md) combines complete
degree-overview context, verified source-list formatting and Gemma 3 12B. The
reported two-turn ECE dialogue now covers the requested requirement categories;
tutoring signup/eligibility and course-information controls were also checked.
This is a targeted development result, not a new overall accuracy score. The
earlier [4B degree-breakdown failures](results/degree_breakdown_check.md) remain
preserved for comparison. The larger model is slower.

The [tutoring signup repair](results/tutoring_signup_fix.md) added missing official
instructions, separated Study Connect evidence, and combined BM25 keyword ranks
with MiniLM ranks. Both reported signup phrasings now give the Penji route in
saved checks; other paraphrases and answer completeness still fail. The older
top-k sweep below used the preceding retrieval/corpus, rather than this pipeline.

The [retrieval tuning experiment](results/retrieval_tuning.md) compared k=3, 5 and 8 on sixteen development/validation questions with fixed data/model/prompt. Provisional AI review favored k=3 (4/13 full answers versus 3/13 and 2/13); it remains the explicitly configured default. Reserved questions were not used; student reference confirmation is pending.

December 4 [campus-resource expansion](docs/campus_resources.md): added 19 official service pages and 194 chunks. Eight targeted retrieval checks found an expected new source in the top three. Saved model smoke answers cover those topics plus a live-bus-arrival abstention check; these are development checks, not a new overall accuracy score. Ordinary RAG remains the default.

The default is ordinary RAG again, following the assignment-focused [rubric review](docs/rubric_alignment.md). The optional [source-rendering experiment](results/rule_rendering.md) passed 7/7 AI-reviewed source-card checks, compared with 4/7 for historical generated answers. Those are deterministic outputs and are not reported as Gemma accuracy. Browser checks and live Gemma web requests are recorded separately in [web interface checks](results/web_interface_check.md) and the later [ECE overview check](results/ece_overview_check.md). Abigail confirmed staff acceptance of local hosting on Ed; public app hosting is not an outstanding requirement.

The [structured evidence + generation pilot](results/structured_pilot.md) preserved one CS BS requirement tree and six ECE prerequisite records, but Gemma's strict full-answer score remained 4/7. Both structured generation and rendering remain optional comparisons; neither is enabled by default.

The November [local generator comparison](results/generator_comparison.md) tested Gemma 3 12B with identical baseline evidence and prompt. Some factual details improved, but strict full-answer success stayed at 6/15 and median model response duration rose from about 2.5 to 9 seconds. That trial retained 4B. The later December overview profile changes context preparation and prompting as well as the generator; it does not establish that 12B alone improves overall accuracy.

The [answer-instruction experiment](results/answer_instruction_comparison.md) tested two prompt revisions with identical evidence and model settings. Neither improved strict full-answer success; both introduced regressions, so the previous default prompt was retained. Candidate prompts and AI-reviewed results are saved for review.

Earlier [retrieval/context comparison](results/retrieval_improvement.md): post-hoc AI review found complete evidence in 11/15 answerable cases versus 7/15, but generated fully correct, complete, supported answers improved only from 5/15 to 6/15. These historical generation results are separate from the new rendered pilot. Reserved questions are untouched.

The [evaluation guide](evaluation/README.md) explains the 25-question setup: 20 development questions, five originally reserved questions, reference-review fields, and a repeatable runner with a human scoring sheet. The reserved questions were used once on December 6 and are no longer unused tuning data. Development and final source-based scores identify the AI reviewer; references still need student confirmation. Conversation development checks use separate dialogue sets.

See [full-catalog development checks](results/catalog_resource_check.md): source/index validation passed; representative answers retrieved relevant evidence, but answer-completeness, personal-record, and cohort-selection failures were also found and preserved. Added guarded personal-record abstention and verified ECE handbook metadata lookups; those lookups do not call the language model. Automated tests cover collection boundaries, PDF reading order, token budgets, citations, cohort boundaries, index consistency/reuse, tuning selection/configuration, and conversation state. Earlier small-corpus checks remain historical in [retrieval results](results/retrieval_smoke_check.md), [generation results](results/gemma_smoke_check.md), and [seven-section results](results/bulletin_expansion_check.md). These are not held-out results or an accuracy estimate.

## Project goal

Build an assistant that answers undergraduate academic-policy and academic-support questions using official Duke sources. Answers should cite supporting sources and explicitly say when the available evidence is insufficient.

## Planned ML approach

Use retrieval-augmented generation (RAG) with a pretrained embedding model and a pretrained language model. No model will be trained from scratch.

Planned flow:

1. Collect a small, curated set of official Duke documents and record their URLs and access dates.
2. Clean the documents and split them into searchable text chunks while preserving source metadata.
3. Embed the chunks with a pretrained embedding model and build a search index.
4. Retrieve relevant chunks for a student's question.
5. Ask a pretrained language model to answer from the retrieved evidence, cite sources, and acknowledge insufficient evidence.
6. Evaluate retrieval, answer correctness, citation support, and behavior when evidence is missing.

## Scope and source selection

- Audience: Duke undergraduate students.
- Topics: undergraduate course selection, majors, minors, certificates, degree/graduation requirements, academic policies, and support.
- Sources: the full official 2026-27 bulletin content (PDF pages 7-3546), 18 curated resource/planning pages, cohort-verified ECE documents, and additional departmental guides. The current build has 8,600 source records and 17,480 chunks; a source record may be one PDF page/entity, not a distinct publication. See [the inventory](docs/source_inventory.md) and [program coverage](docs/program_coverage.md).
- Limits: older entry-year bulletins are not comprehensively collected. Most discovered departmental guides still need manual edition/cohort review. Listings do not establish live seats, term availability, individual course eligibility, or personal degree-audit results.
- The prototype will not access private student records or perform university transactions.

## Folder structure

```text
data/
  raw/          Original source text or documents
  processed/    Cleaned text, chunks, and source metadata
  indexes/      Generated embeddings and retrieval indexes
docs/           Source inventory, design decisions, and project notes
notebooks/      Exploratory experiments, if needed
models/         Model loading configuration and references (weights cached separately)
videos/         Required demo and technical walkthrough (not recorded yet)
src/            Application, ingestion, retrieval, and generation code
web/            Bluebook HTML template, CSS, JavaScript and SVG assets
tests/          Automated checks as functionality is added
evaluation/     Evaluation questions, expected evidence, and scoring notes
results/        Evaluation outputs and figures for the final report
README.md       Project overview and setup outline
ATTRIBUTION.md  Record of AI assistance and other external contributions
```

Empty folders contain `.gitkeep` placeholders so Git can preserve them.

## Setup and running

Use the project `.venv`; ingestion now uses MiniLM's fast tokenizer to fit oversized PDF text into its input budget. Retrieval uses Sentence Transformers, collection uses Beautiful Soup and PDF tools, and generation calls local Ollama. No hosted API keys are required. The current development interpreter is Python 3.14.2. Run commands from the project root.

```powershell
python --version
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Select the project `.venv` interpreter in VS Code for embedding retrieval. See the retrieval guide below for environment setup.

Follow [the source collection guide](docs/source_collection.md) to save reviewed text files and register them in `data/sources.json`. Then run:

```powershell
.\.venv\Scripts\python.exe src/ingest.py
```

This writes `data/processed/chunks.jsonl`, one JSON object per chunk, including source title, URL, access date, and PDF/cohort provenance where applicable. It starts with 120-word windows and 24-word overlap, then splits oversized windows by actual tokenizer offsets to fit 256 tokens. Review source applicability before using the evidence. Rebuild the index after changing chunks; unchanged text vectors are reused for the same model identifier. Use `--fresh` after changing weights under that identifier.

To inspect CLI options:

```powershell
python src/ingest.py --help
```

Embedding retrieval is implemented in `src/retrieve.py`. See [retrieval setup and explanation](docs/retrieval.md) for commands and model-selection rationale. Single-question answer generation is implemented in `src/answer.py`; see [SETUP.md](SETUP.md) for local Gemma setup.

## Evaluation plan

Create a small, manually reviewed question set with expected supporting sources. Include answerable questions, questions outside the selected sources, and questions with insufficient or ambiguous evidence. Keep evaluation questions separate from development examples where practical.

Planned checks:

- Retrieval: does the retrieved context contain the expected evidence?
- Answers: are the factual claims supported by that evidence?
- Citations: do the cited sources support the associated claims?
- Insufficient evidence: does the assistant acknowledge gaps instead of inventing an answer?

Metrics, evaluation questions, and results will be documented as the project develops.

## Implementation milestones

- [x] Create project folders and README outline.
- [x] Define initial scope and source inventory.
- [x] Collect and chunk a small source set.
- [x] Implement and inspect embedding-based retrieval.
- [x] Add evidence-prompted answer generation and citations (initial checks only).
- [x] Evaluate the complete pipeline and document limitations (AI-assisted scores; student review pending).
- [ ] Prepare the final report and demonstration.

The [model guide](docs/model_explanation.md), [preprocessing comparisons](docs/preprocessing_impact.md),
[self-assessment review](docs/self_assessment_review.md) and
[submission plan](docs/submission_plan.md) support the technical walkthrough.
The official-template `SELF_ASSESSMENT_DRAFT.docx` keeps video-dependent claims
pending until recording. The self-assessment is submitted as an editable DOCX,
separately from the public repository link.

## Limitations

Answers depend on source coverage, document freshness, retrieval quality, and language-model behavior. Citation-ID validation checks that referenced passages exist; it does not prove that every claim is supported. Prompt-based insufficient-evidence behavior must be evaluated. Official Duke sources remain the authority for policy decisions.

## AI assistance and attribution

AI coding tools are permitted by the course. Document AI-generated code in `ATTRIBUTION.md` and in comments alongside that code. Keep this record current as each implementation step is added. See `ATTRIBUTION.md` for assistance used so far.
