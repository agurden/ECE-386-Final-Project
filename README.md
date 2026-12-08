# Bluebook: Duke Undergraduate Academic Assistant

Bluebook helps Duke undergraduates find academic-policy, degree-planning and
student-support information in downloaded official Duke sources. This is
Abigail Gurden's (asg66) individual ECE 386 Applied ML final project.

## What it Does

Bluebook answers text questions with source citations and links in a local web
app or terminal. It resolves short follow-ups using bounded question history,
retrieves fresh evidence with pretrained MiniLM embeddings plus BM25, and uses
local Gemma 3 12B to generate answers or report insufficient evidence. Separate
application guards handle private-record requests.

## Quick Start

For a fresh installation, follow [SETUP.md](SETUP.md). On the prepared development
machine, open Ollama, then run from this folder:

```powershell
.\.venv\Scripts\python.exe src/web.py
```

Open [Bluebook at http://127.0.0.1:8000](http://127.0.0.1:8000).
If it is already running, use that window; the launcher rejects duplicate servers.
Generation uses the local Ollama HTTP API, without a hosted API key.
Model downloads require internet access; saved-source queries do not refresh websites.
First-request model loading can take several minutes.

Other entry points:

```powershell
.\.venv\Scripts\python.exe src/chat.py
.\.venv\Scripts\python.exe src/answer.py "Where can I get free tutoring?"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The earlier 4B baseline is selectable with `--config models/gemma3-4b.json`
after downloading that model. See [model configurations](models/README.md).

## Video Links

- [Nontechnical demo](https://youtu.be/Oge5pm5cuSk) (uploaded December 7).
- [Technical walkthrough](https://youtu.be/Jk_ov_qi9Uc) (uploaded December 7).

Both viewing links are also in [videos/README.md](videos/README.md). Required
lengths are 3–5 minutes for the demo and 5–10 minutes for the technical walkthrough.

## Evaluation

The [final evaluation](results/final_evaluation.md) used the frozen configuration
on five previously unused questions. These are **AI-assisted source-based
judgments; Abigail reported reviewing the evaluation on December 7**. The
original AI scores are retained unchanged and are not independently student-scored
gold labels or a general Duke-question accuracy estimate. See the
[student review record](results/student_review_20261207.json).

| Metric | Result |
|---|---:|
| Complete retrieval evidence | 3/4 answerable cases |
| All claims correct | 3/4 answerable cases |
| Complete answers | 3/4 answerable cases |
| Supported citations | 3/4 answerable cases |
| Correct, complete and supported together | 2/4 answerable cases |
| Correct abstention on live appointment availability | 1/1 unanswerable case |
| Runtime errors | 0/5 cases |

Median end-to-end time was 23.978 seconds, including a 179.304-second first
request. All five used actual generation. No tuning followed the reserved run;
those questions are now used evaluation data. Software tests check program
behavior separately from answer quality.

The [results index](results/README.md) links controlled retrieval, prompt and
4B/12B comparisons, targeted ECE/tutoring conversations, raw outputs and known
failures. A citation-ID check does not prove that a claim follows from a source.
The selected degree-overview profile changes context, prompting and model size
together, so its development improvements cannot be attributed to size alone.

## Source coverage and limitations

The ordinary RAG pipeline is **not trained or fine-tuned**. The current snapshot
contains 8,600 source records and 17,480 chunks, including the 2026–27 bulletin,
departmental planning materials and campus resources. Records can represent
individual pages, rather than unique publications. Coverage and cohort
applicability are incomplete: see [source inventory](docs/source_inventory.md)
and [program coverage](docs/program_coverage.md). The assistant cannot see
private records or live appointments, enrollment or course availability.

## Recorded example

After asking about free tutoring, the student asks **“How do I sign up?”**
The recorded response identifies Penji and Duke-email access. One answer excerpt:

> You must be currently enrolled in the relevant Duke course to join a peer education group [2].

The original answer, citation [2], source passages and follow-up rewrite are
preserved in the [real web smoke-check dialogue](results/cleanup_web_smoke.json).
This is a development example, separate from the final evaluation above.

## Understand the implementation

Start with the [model explanation](docs/model_explanation.md) and
[code map](docs/code_map.md). The main path is:

![Bluebook pipeline: prepare Duke source chunks and MiniLM embeddings, then resolve each question, retrieve with MiniLM and BM25, generate with Gemma, and validate citation IDs before displaying answers.](docs/assets/pipeline.png)

Preparation builds the local knowledge base; each question retrieves fresh evidence
from that saved snapshot. [Open the diagram at full size](docs/assets/pipeline.svg).

See [context preparation](docs/context_layout.md), [conversation design](docs/conversation.md),
[preprocessing evidence](docs/preprocessing_impact.md), and [edge cases](docs/edge_cases.md).
Optional structured rendering is a historical comparison, disabled in the default.
No generated demo answers are hardcoded into the active assistant.

## Repository layout

| Path | Purpose |
|---|---|
| `src/`, `web/` | Python pipeline and local browser UI |
| `data/raw/`, `data/sources.json` | Saved evidence and provenance |
| `data/processed/`, `data/indexes/` | Rebuildable chunks/index; excluded from Git |
| `models/` | Configurations and prompt variants; weights cached outside the repository |
| `tests/` | Offline unit/integration checks; optional browser QA |
| `evaluation/`, `results/` | Questions, scoring tools, final and development evidence |
| `docs/` | Explanations, design decisions and submission notes |
| `videos/`, `notebooks/` | Final video files and links; reserved exploration folder |
| `tmp/` | Ignored local logs, intermediate files and document-render QA |

AI-generated code and documentation are recorded in [ATTRIBUTION.md](ATTRIBUTION.md)
and code comments. See the [submission plan](docs/submission_plan.md) and
[self-assessment review](docs/self_assessment_review.md). Local hosting was accepted
by staff on Ed according to Abigail. The demo is uploaded and Abigail confirmed
viewers could play it. The technical walkthrough is also uploaded. Public
source-repository publication and final submission fields remain pending.
