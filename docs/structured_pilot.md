# Structured source pilot

This bounded pilot covers six ECE courses (110L, 230L, 250D, 270DL, 280L, 331L)
and the Computer Science BS requirements in the collected 2026-27 bulletin.
It is AI-assisted source curation and deterministic parsing/routing, not training,
a new embedding model, an arbitrary-program parser, or a student degree audit.
Its generated records remain pending student source review.

Current behavior is documented in [source-based rule answers](rule_rendering.md):
the renderer is now optional and ordinary RAG is restored as the default. The generation experiment below remains
available explicitly and its historical scores are unchanged.

## What the code does

`data/structured_pilot_seeds.json` identifies the official source records and
curated top-level section operators. It contains source IDs, not canned answers.
`src/structured.py build` reads the unchanged local source texts and writes
`data/structured/pilot.json`:

- Bullet symbols retain parent/child relationships across pages. Wrapped lines
  stay attached to their bullet, with source IDs and line spans.
- A syntactic rule preserves a parent alternative followed by two explicit
  'one of' child groups as `EITHER parent OR (group one AND group two)`.
- All explicit course strings, counts and qualifications remain source-derived.
  A curated section-mode map distinguishes all-required rows from choosing one.
  Systems 'choose one' was checked against the explicit departmental statement;
  the two bulletin pages were visually inspected. This semantic interpretation
  is documented curation, not a fully automatic inference from arbitrary bullets.
- Optional concentrations and distinction sections are excluded. Five requirement
  sections have separate citation labels, correctly linked to their PDF pages.
- Course records extract only their own labeled prerequisite/corequisite fields,
  keeping original AND/OR wording. They do not retrieve reverse relationships
  merely because another course mentions the target.
- Where the catalog field is absent, the record says absence does not mean no
  prerequisites. For two courses, separate ECE-minor planning guidance supplies
  a scoped, explicitly partial relationship. It is not promoted to a universal
  complete course-enrollment rule.

The department CS page differs from the bulletin on some AI course numbers and
contains cohort-specific statements. It is used to check grouping semantics and
detect the explicit AI-course-list difference for disclosure;
its course lists are not silently substituted into the requested bulletin year.
Every raw source has a SHA-256 hash. Seeds or source text changes invalidate the
artifact until rebuilt; missing list parents and unsupported alternative patterns
raise errors instead of guessing.

## Try it in small steps

Build the artifact:

```powershell
.\.venv\Scripts\python.exe src/structured.py build
```

Inspect retrieved facts without loading any language model:

```powershell
.\.venv\Scripts\python.exe src/structured.py show "What prerequisites does ECE 230L have?"
.\.venv\Scripts\python.exe src/structured.py show "What are the computer science BS requirements in the 2026-27 bulletin?"
```

Then ask the unchanged Gemma 3 4B model to summarize the pilot evidence:

```powershell
.\.venv\Scripts\python.exe src/answer.py "What prerequisites does ECE 331L have?" --config models/gemma3-structured-rag.json
```

Both structured generation and rendering are opt-in. Outside the pilot's narrow name/type/question matches,
normal embedding retrieval is used. Historical academic years, entry-cohort
questions and multi-course prerequisite comparisons are not routed into this
current-snapshot pilot. Existing private-record guards and verified handbook
lookups still run first. The original embedding corpus/index is unchanged; no index rebuild is needed.

## Experiment

`evaluation/structured_pilot_questions.json` defines seven development cases and
source-derived reference checks. The questions were chosen around this pilot's
sources and known failures, so they are not held out or representative of all
Duke advising questions. `src/check_structured.py` compares existing evidence
against structured evidence with the same baseline prompt/model/options.

```powershell
.\.venv\Scripts\python.exe src/check_structured.py --output-dir results/evaluation/my-structured-trial
```

Always use a new directory. The runner reuses and labels two exact historical
baseline results and generates the other five baselines. A second trial can
reuse all seven baseline arms via `--reuse-baseline DIRECTORY`. Failures keep
their passages. Metadata hashes the questions, code, artifacts and old baselines.

See `results/structured_pilot.md` for findings. Better source structure does not
guarantee that the model preserves every condition in its final answer.
The final paired run and opt-in app smoke test are under
`results/evaluation/structured-pilot-final/`; baseline arms remain explicitly
labeled as reused. Parser and generated-model quality must be assessed separately.
