# Attribution and AI Assistance

## Course requirement

Document AI-generated code here and with comments in the relevant code files. Update this record with each AI-assisted implementation step.

## Attribution scope and file index

OpenAI Codex generated or substantially modified the first-party application,
collection/evaluation utilities, tests and browser assets listed below under
Abigail's direction. Each file's header discloses that assistance and points to
this log; the header covers the implementation throughout that file. Additional
comments identify important later additions. The dated log records the requested
work, affected behavior, checks and limitations. Attribution does not imply that
Abigail independently wrote the generated implementation or has finished reviewing it.
Her reported contributions include choosing scope/models, directing changes,
testing conversations and identifying irrelevant or incomplete answers.

### Commented application, test and interface files

| File | Attribution comment line |
|---|---:|
| `src/analyze_preprocessing.py` | 2 |
| `src/answer.py` | 3 |
| `src/audit_coverage.py` | 3 |
| `src/chat.py` | 2 |
| `src/check_campus_resources.py` | 2 |
| `src/check_catalog_answers.py` | 3 |
| `src/check_rendered.py` | 2 |
| `src/check_structured.py` | 2 |
| `src/collect_bulletin.py` | 3 |
| `src/collect_catalog.py` | 3 |
| `src/collect_departmental.py` | 3 |
| `src/collect_program_guides.py` | 7 |
| `src/collect_resources.py` | 3 |
| `src/collect_sources.ps1` | 1 |
| `src/context_layout.py` | 2 |
| `src/evaluate.py` | 2 |
| `src/evaluate_chat.py` | 2 |
| `src/evaluate_prompt.py` | 2 |
| `src/ingest.py` | 3 |
| `src/render_rules.py` | 2 |
| `src/retrieve.py` | 3 |
| `src/scope.py` | 3 |
| `src/structured.py` | 6 |
| `src/summarize_evaluation.py` | 2 |
| `src/tune_retrieval.py` | 2 |
| `src/web.py` | 2 |
| `tests/browser_web_check.py` | 6 |
| `tests/test_answer.py` | 3 |
| `tests/test_chat.py` | 2 |
| `tests/test_collect_bulletin.py` | 3 |
| `tests/test_collect_catalog.py` | 3 |
| `tests/test_collect_resources.py` | 3 |
| `tests/test_context_layout.py` | 2 |
| `tests/test_evaluate.py` | 2 |
| `tests/test_evaluate_prompt.py` | 2 |
| `tests/test_ingest.py` | 3 |
| `tests/test_program_guides.py` | 3 |
| `tests/test_render_rules.py` | 2 |
| `tests/test_retrieve.py` | 3 |
| `tests/test_scope.py` | 3 |
| `tests/test_structured.py` | 2 |
| `tests/test_summarize_evaluation.py` | 2 |
| `tests/test_tune_retrieval.py` | 2 |
| `tests/test_web.py` | 2 |
| `web/static/app.css` | 1 |
| `web/static/app.js` | 1 |
| `web/static/duke-chapel.svg` | 1 |
| `web/static/favicon.svg` | 1 |
| `web/static/icons.svg` | 1 |
| `web/templates/index.html` | 2 |

### Configurations and saved prompts

The following model configurations and prompt texts were AI-generated or
AI-assisted. Their specific baseline/experiment/selected-profile roles are
documented in `models/README.md` and the dated log. JSON does not permit comments,
so its attribution is recorded here and in that README. Saved prompt text is
kept verbatim: inserting an attribution sentence into a prompt would change the
model input and invalidate a frozen comparison.

- `models/gemma3-12b.json`
- `models/gemma3-4b.json`
- `models/gemma3-overview.json`
- `models/gemma3-rag.json`
- `models/gemma3-structured-rag.json`
- `models/gemma3-structured.json`
- `models/gemma3.json`
- `models/prompts/baseline.txt`
- `models/prompts/requirements-v1.txt`
- `models/prompts/requirements-v2.txt`

`requirements.txt`, `requirements-lock.txt` and `.gitignore` also contain
AI-assistance comments. The lock file is tool-generated dependency metadata,
not a claim of authorship over installed packages. AI-assisted seeds, question
sets, reference drafts, scores and generated reports are described in their
collection/evaluation entries; AI reviews remain explicitly labeled as such.

### Historical code, local helpers and external material

Historical `results/**/*.py.txt` snapshots retain their original attribution
comments and bytes. `results/archive/path_map.json` resolves moved paths. The
ignored first-party `tmp/*.py` and `tmp/submission/*.{py,ps1}` helpers have their
own attribution comments; the audit lists them separately. They are local
development/document-QA tools, not required application dependencies.

Duke authored the downloaded HTML/PDF/source text in `data/raw/`; URLs, dates
and provenance identify those sources. They are not AI-authored academic policy.
Installed packages, pretrained weights, the local environment and Playwright's
vendored QA dependencies retain their external authorship and licenses. They
are excluded from the first-party AI-code count. Model/library references are
in `docs/model_explanation.md`, `models/README.md`, SETUP and the dated entries.

## Assistance log

### December 7, 2026 - Final pre-push assignment and bundle audit

- Tool: OpenAI Codex, explicitly requested by Abigail before pushing. Re-read
  original assignment/handout requirements and compared them with the current
  source, submission files and selected ML claims. Verified required README
  order/single-paragraph overview, local setup links, required folders, model
  configuration, both video links/files and attribution headers in 50 code/UI files.
- Inspected 9,232 Git-eligible files at audit time. All 8,600 source records have
  their raw text in the upload set; generated indexes, environment, temporary
  files and self-assessment DOCX copies are excluded. No eligible file exceeds
  GitHub's 100 MiB blocking limit. No files were staged, committed or pushed.
- Copied the source upload set (excluding separately checked MP4s) to an ignored
  isolated folder and ran all 110 unit tests successfully. Ran ingestion there
  from saved source files with the cached tokenizer; it recreated all 17,480
  chunks byte-for-byte identically to the selected dataset. Original chunks and
  final evaluation were not modified. Dependency `pip check` passed.
- This checks source packaging with the existing installed dependencies and
  tokenizer cache, not a newly installed environment or new model-quality test.
  No embedding rebuild, generation or reserved-question rerun was performed.
  `results/final_submission_audit.json` records checks and remaining delivery steps.
- The 7-point preprocessing item asks for model-performance impact. Input-validity
  and extraction-scope measurements plus combined qualitative QA changes are
  documented, with confounding limits disclosed. Staff determine sufficient
  impact, substantive contribution and non-overlap; the requested 103 is not
  a guaranteed grade. No new ML mechanisms or unsupported training claims added.
- Clarified stale setup-era reserved-question language in `evaluation/README.md`;
  kept frozen references and original reviewer metadata unchanged. Remaining:
  public repository publication, URL in the DOCX, and actual Gradescope submission.

### December 7, 2026 - Keep self-assessment copies out of the public repository

- Tool: OpenAI Codex, after Abigail noted that multiple self-assessment versions
  should not be uploaded. Updated `.gitignore` to exclude `SELF_ASSESSMENT*.docx`
  and temporary Office lock files. The editable current form and older copies
  remain local; the current form is submitted separately on Gradescope.
- Verified all three current self-assessment files are ignored and the videos
  remain eligible for Git. No files were deleted, staged, committed or pushed.

### December 7, 2026 - Following-directions subtotal update

- Tool: OpenAI Codex, after Abigail asked about the stale 8/15 subtotal.
  Checked both video-delivery boxes and the README video-links box based on
  the supplied recordings/links, guided recording process and measured lengths.
  This supports 13 raw points before the self-assessment submission item.
- Abigail then explicitly directed treating the self-assessment as complete
  for her intended submission. Checked its 3-point item in that intended
  submission copy. Following Directions now has 16 raw points capped at 15;
  the total requested is 103/103, not an awarded grade. No Gradescope upload
  or repository publication was performed or claimed by the assistant.
- Preserved ML claim wording, scores and verified line evidence. Updated only
  the completed delivery checkboxes and totals, keeping template formatting.
  The fifteenth optional ML claim still needs its video timestamp. Rendered
  and inspected the edited DOCX before delivery. Current record:
  `results/following_directions_update.json`.

### December 7, 2026 - Repository video checks

- Tool: OpenAI Codex. After Abigail placed both final MP4s in `videos/`, read
  their MP4 movie-header durations and file sizes. Demo: 205.683 seconds,
  14,467,618 bytes; walkthrough: 577.536 seconds, 89,078,556 bytes. Both satisfy
  the assignment's duration limits and GitHub's regular 100 MiB per-file limit.
- Added repository-relative MP4 links and measured durations to the videos
  README and updated submission/review notes. Kept the student-supplied names
  and bytes unchanged. Recorded hashes, ignore status and metadata in
  `results/video_submission_check.json`. No LFS configuration was needed,
  and no files were staged, committed or pushed by the assistant.
- The size/header checks do not constitute independent review of narration or
  factual claims. Original evaluation evidence and runtime code remain unchanged.

### December 7, 2026 - Technical walkthrough link

- Abigail supplied https://youtu.be/Jk_ov_qi9Uc as her technical walkthrough.
  OpenAI Codex added the link to README, `videos/README.md` and submission/review
  notes. Final duration and the model-explanation timestamp are requested;
  no independent playback/content inspection is claimed.
- The handout requires video files in the repository as well as direct links.
  Explained copying the final MP4 exports into `videos/` and checking sizes
  before committing. Git and Git LFS are installed; neither a commit nor a
  public repository was created in this step. Runtime code/data are unchanged.

### December 7, 2026 - Self-assessment evidence line numbers

- Tool: OpenAI Codex, requested after Abigail noted that the self-assessment
  evidence pointers lacked line numbers. Added verified file/line ranges and
  function or report-section anchors for all fourteen existing ML claims.
  Kept claim wording, point values, reflection and checkboxes unchanged.
- Saved a separate line-referenced DOCX to preserve the open earlier copy.
  The official template's formatting and other package parts are preserved;
  only the fourteen evidence cells differ from the prior populated form.
  Rendered and inspected the edited document. Fifteenth claim remains reserved
  for the technical video link and actual explanation timestamp.
- Recorded source hashes and locator validation in
  `results/self_assessment_evidence_locators.json`. Later code edits should
  revalidate these references before submission. No runtime code or scores changed.

### December 7, 2026 - Student evaluation review and reflection approval

- Abigail reported reviewing the evaluation and explicitly approved the
  reflection. OpenAI Codex recorded that status in README, final evaluation
  narrative, reflection and submission notes, with a separate
  `results/student_review_20261207.json` provenance record.
- No score changes were requested. Original AI scores, references, model
  outputs and frozen evaluation artifacts remain unchanged; student review is
  not relabeled as independent student scoring. Approved reflection answer
  text is unchanged and already appears in the current self-assessment DOCX.
- Updated the technical video status to recorded/export-upload pending based
  on Abigail's report. Link, timestamps, final duration verification, repository
  publication and final DOCX completion remain delivery tasks. No runtime code,
  model settings or data were changed, and the DOCX was not rewritten in this step.

### December 7, 2026 - README pipeline diagram

- Tool: OpenAI Codex. At Abigail's request for a more aesthetic filming visual,
  replaced the README's text-arrow block with an original two-stage diagram.
  Authored `docs/assets/pipeline.svg` with an AI-attribution comment, accessible
  title/description, model roles, source/index preparation, per-turn retrieval,
  generation and citation-ID checking. `docs/assets/pipeline.png` is its rendered
  preview for Markdown compatibility; the editable SVG is linked at full size.
- This is an explanatory overview of the existing ordinary RAG path. Separate
  private-record guards and verified handbook lookups are noted explicitly.
  No application behavior, model prompts/configuration or evaluation data changed.

### December 7, 2026 - README review before technical filming

- Tool: OpenAI Codex, requested by Abigail to confirm README completeness before
  filming. Rechecked the original dashboard/handout README requirements and
  current project files. Kept the required section order; moved scope details
  so What it Does is exactly one paragraph. Added a short excerpt from the saved
  real tutoring dialogue and clarified preparation versus per-question processing.
- Recorded Abigail's confirmation that other people could play her demo link.
  Technical walkthrough link, repository publication and final submission remain
  pending; no unrecorded video or unreviewed quality score is marked completed.
  Clarified the handout's request to retain final video files in `videos/` as well
  as direct viewing links. Corrected a stale baseline-model sentence in SETUP.
- Documentation only: no code, model inputs, corpus, index or evaluation scores
  changed. Checked required headings/order, one-paragraph description, local links,
  model/corpus metadata and the example against the saved dialogue. The README's
  substantive overview is ready for filming; remaining link/status fields will
  be completed when their deliverables exist.

### December 7, 2026 - Demo video link

- Tool: OpenAI Codex. Abigail supplied her recorded demo link,
  https://youtu.be/Oge5pm5cuSk, for inclusion in the project documentation.
- Added the link to README, `videos/README.md`, submission plan and self-assessment
  review notes. The web tool could not access playback; no independent video
  duration/content assessment or rubric checkbox completion is claimed.
  Technical walkthrough remains pending. No code, model settings or evaluation
  evidence was changed; the DOCX was not modified in this step.

### December 6, 2026 - Final attribution audit

- Tool: OpenAI Codex, explicitly requested by Abigail to check attribution
  throughout the codebase. Inspected actual source headers and matched them
  to the existing implementation log, including tests, UI code and SVG assets.
- All 50 first-party application/test/interface files already had valid
  attribution comments. Eight ignored local helpers identified Codex but lacked
  a pointer to this log; added explicit header pointers, with unchanged Python
  ASTs. No application-code edits were needed. Added the file index and configuration,
  prompt, helper, snapshot and external-source scope statements above.
- Added an explicit no-inline-comment explanation to `models/README.md` for
  JSON and frozen prompts. Did not insert comments into model inputs, alter
  historical snapshots, or relabel external source/dependency code as AI-authored.
- `results/attribution_audit.json` records comment locations, hashes and scope;
  the check confirms unchanged application code, configs, prompts and snapshots.
  This verifies disclosure coverage, not a prediction of staff grading or a
  substitute for Abigail's review and technical explanation.


### December 6, 2026 - Final codebase cleanup

- Tool: OpenAI Codex, explicitly requested by Abigail before recording videos.
- Consolidated README around the selected app and final evidence; corrected the
  stale 4B default in `models/README.md`; added `docs/code_map.md`,
  `results/README.md`, `videos/README.md` and cleanup/archive documentation.
  Archived 25 loose trial outputs and code snapshots without changing their
  bytes; `results/archive/path_map.json` records old/new paths and SHA-256.
  Repaired current Markdown links and removed five redundant folder markers.
  Historical JSON/manifests, comparison utilities and original evaluation
  evidence remain available. Ignored `tmp/` retains internal authoring/QA helpers.
- Updated only the Ollama connection-failure message in `src/answer.py` to use
  the configured model; added a regression test in `tests/test_answer.py`.
  Added nearby AI-attribution comments. Corrected the PyMuPDF dependency comment.
  No successful-inference behavior, prompts, model settings, corpus or index was changed.
- Verification: all 110 tests passed; `pip check` passed; source/test compilation,
  AST comparison, archive hashes and frozen-input hashes passed. Restarted the
  current local app and recorded an actual two-turn tutoring/signup smoke check
  and a separate private-GPA guard check. These are readiness checks, not new
  held-out accuracy. Details: `results/codebase_cleanup.md`,
  `results/codebase_cleanup_verification.json`, `results/cleanup_web_smoke.json`.
- Checked the clean-codebase cohesion item and updated the capped cohesion
  subtotal to 15/15 (16 raw). The earlier DOCX was open in Word; saved the new
  `SELF_ASSESSMENT_UPDATED.docx` without overwriting the user's open copy.
  Preserved the official template package except `word/document.xml`, rendered
  all five pages for inspection, and kept video-dependent claims pending.
  Abigail must still review the reflection/scores and record/explain the videos.

### December 6, 2026 - Model understanding, final evaluation and self-assessment

- Tool: OpenAI Codex. Abigail authorized finishing the model explanation, evaluation and self-assessment before recording videos on December 7. She confirmed that staff accepted local hosting on Ed and that she already posted her late-submission notice. Updated current rubric/deployment/submission notes accordingly; no new external messages or public deployment were performed.
- Added explanatory comments in `src/retrieve.py`, `src/answer.py`, `src/ingest.py` and `src/chat.py`, and authored `docs/model_explanation.md` covering attention Q/K/V and masks, MiniLM encoding/mean pooling, normalized retrieval, BM25/RRF, Gemma causal generation, inference settings, context/history and citation limitations. Read the official MiniLM model card/config, Sentence Transformers documentation, BERT/MiniLM/Sentence-BERT/Transformer/RAG papers, Google Gemma 3 report/architecture explanation and Ollama parameter/context docs; primary links are in the guide. Preserved pre-comment files and SHA/AST metadata in `results/documentation_code_baseline/` and verified unchanged executable ASTs in `results/documentation_behavior_check.json`. No runtime behavior, corpus, index, model weights or selected configuration was changed for these explanations.
- Before running the five previously unused reserved questions, checked saved Duke source sections and froze explicit expected facts in `evaluation/final_reserved_references.json`, with source/code/config hashes in `results/final_evaluation_manifest.json`. Used the existing real RAG/Gemma runner once, retaining outputs/errors and the original blank human score sheet in `results/evaluation/final-reserved-20261206/`. Then wrote a separate, explicitly attributed source-based AI review and CSV. Student confirmation remains pending; the references were not marked student-reviewed or supplied to the model. No tuning followed the run. All five cases used Gemma, including the live-availability abstention; no guard/lookup success was credited to it.
- Added `src/summarize_evaluation.py` and three substantive tests covering failure denominators, complete attributed reviews and guard/model separation. It calculates counts from supplied judgments, not semantic truth. The reserved check has 3/4 full retrieval, 3/4 fully correct, 3/4 complete, 3/4 citation-supported, 2/4 strict full answers, 1/1 correct abstention and 0/5 runtime errors. Median end-to-end time is 23.978s; the first request including setup took 179.304s. Added `results/final_evaluation.md` and `docs/edge_cases.md` with definitions, case-level explanations, historical/current distinctions and limitations. These small AI-scored counts are not a population accuracy estimate.
- Added `src/analyze_preprocessing.py` to measure existing controls without writing the corpus/index. The same cached tokenizer found 197/17,159 initial word windows over the 256-token embedding limit (maximum 2,559); fitting produced 17,480 windows with zero violations. A same-HTML, same-parser ARC comparison removed the separate Study Connect mention (1 to 0) while retaining the Peer Tutoring URL and enrollment condition. Saved measured artifacts in `results/preprocessing_impact/` and discussed input-quality versus QA outcomes in `docs/preprocessing_impact.md`. This is an analysis of existing processing, not new model tuning or a claim of isolated answer-accuracy gain.
- Used the documents skill and the official `self_assessment_template.docx` found in Downloads, retaining its SHA-256. Prepared `SELF_ASSESSMENT_DRAFT.docx` with Abigail Gurden/asg66, fourteen evidence-backed proposed ML claims, checked current items only, pending publication/video fields, and reflection drafts. The hardest-challenge/agentic-tool paragraph uses Abigail's stated experience; pride/future-work wording is proposed for her review, not an invented record of personal feelings or code authorship. `docs/student_reflection.md`, `docs/self_assessment_review.md` and `docs/submission_plan.md` explain remaining personal/video review and the template's 2-versus-3-point reflection discrepancy. The fifteenth ML row is left blank for the model-explanation video item after recording. Requested points are not promised grades.
- Filled only `word/document.xml`; all other original DOCX package parts remain byte-identical. Used bundled Python/lxml and read-only native Microsoft Word export because the Windows bundle has no LibreOffice executable, then bundled Poppler to rasterize and inspected all five reference/final pages. Original styles, section geometry, table structure and template text are preserved. Internal authoring/render scripts and QA artifacts are under ignored `tmp/submission/`; the renderer closes only its own hidden automation process and leaves the user's visible Word session untouched. The source template remains unchanged. No PDF replaces the required editable DOCX.
- Updated README/evaluation/rubric/web notes and retained original experiment artifacts. All 109 software tests pass, separately from factual-answer metrics. Final verification records source/reference integrity, unchanged runtime ASTs, template fidelity and output artifacts. Abigail remains responsible for reviewing the AI-authored material and explaining the model/code in her own words.

### December 5, 2026 - ECE overview and active-server fix

- Tool: OpenAI Codex. The student supplied an ECE graduation-breakdown answer about second majors/minors/certificates and requested supporting courses, core classes, electives and humanities/general education. Reproduced the exact resolved question with the current backend: it retrieved the complete ECE degree-planning requirement section and catalog program, unlike the browser's older selections. Found three simultaneous Bluebook launches (Python launcher/worker pairs), including the original older worker. The preceding single-PID restart and readiness/GPA checks had not proved that the browser used the revised retrieval implementation; that earlier deployment verification was insufficient.
- Stopped only verified project `python.exe ... src/web.py` launches, checked the listener was gone, and started one current instance. Added a local-listener startup check in `src/web.py` to reject ordinary duplicate launches on an occupied port, plus a startup backend revision in `/api/health` so QA can identify stale code. The check is a preflight, not an atomic cross-process lock. Added a real-socket regression in `tests/test_web.py`. AI-generated changes have code comments. All 100 software tests passed. Confirmed the active backend revision matched the current web/chat/answer/retrieval files and a duplicate launch exited with the occupied-port error.
- Created attributed diagnostic drivers under ignored `tmp/` and preserved real model outputs under `results/ece-*` and `results/requirement-sections-pilot.json`. Compared a bullet-organization prompt, source-derived HTML list outlines with exact evidence substring checks, and a response-section schema using frozen retrieved evidence. These 4B experiments retained omissions, incorrect grouping, false abstentions or citation failures; none was deployed. A same-evidence/prompt/options comparison with the already-installed Gemma 3 12B is recorded separately. These are post-hoc development cases, not held-out accuracy, training, or a source-rule engine. No academic facts were embedded in application answers or prompt examples.
- Added `src/context_layout.py` and optional `prefer_degree_overview` / `preserve_source_layout` integration in `src/answer.py`. Broad single-degree questions can use a complete degree-planning overview instead of merging it with a differently grouped major-only catalog list; course queries, comparisons, explicit cohorts and missing/incomplete overviews retain their evidence. The generic HTML formatter verifies the entire accordion section against the indexed word sequence and rechecks the rendered text after removing added bullet markers. Missing/changed/unsupported HTML falls back unchanged. It reads only local sidecars inside the raw-source directory, records a decoded-HTML text hash, and retains original candidates when context changes. No ECE course names, credit totals or academic answers are encoded in these functions.
- Copied the previously fetched official Duke HTML to `data/raw/ece-degree-planning.html` for layout restoration. The requirement section's words match the existing indexed text exactly; the content snapshot date remains the original date and the layout capture is separate. Duke authored the HTML. Added six substantive context-selection/layout tests in `tests/test_context_layout.py`; with the server test, all 106 software tests pass. Updated `src/evaluate_chat.py` to hash the context module and source inventory as well as existing inputs. Added AI-generated development cases in `evaluation/ece_overview_conversations.json` and source/context explanation in `docs/context_layout.md`.
- The verified-layout + single-overview + 12B + source-faithful prompt candidate covered all requested ECE requirement categories in two frozen-evidence phrasings (`results/archive/development/ece-verified-layout-trial.json`). Tested the complete pipeline in seven real conversational turns (`results/ece-overview-conversations.json`): the reported graduation-to-ECE dialogue, an explicit category question, tutoring signup/eligibility, course information and the existing private-record guard. Performed two additional real web API turns for ECE and mechanical engineering (`results/ece-overview-web.json`) with a verified backend revision/model; no fake production answers were used. These are AI-reviewed development examples, not independently student-scored or held-out accuracy. Source qualifications and exhaustive prerequisite/elective logic still require review.
- Selected the combined profile as `models/gemma3-overview.json` and copied it to the default `models/gemma3.json`; preserved the previous default byte-for-byte as `models/gemma3-4b.json`. The model was already installed; no new weights or dependencies were downloaded for this change. The original `SYSTEM` baseline remains available. This is ordinary RAG with context preparation and a different pretrained generator/prompt, not fine-tuning, source-rule rendering or hardcoded demo answers. The observed ECE follow-up took about 73 seconds; tutoring turns about 14–18 seconds. Do not attribute the combined improvement to model size alone or claim it reverses the older overall model-comparison score.
- December 6 completion: reconciled README/setup/conversation/rubric notes with the selected configuration, retained failed experiments and historical reports, and added `results/ece_overview_check.md` plus final artifact/build verification. Confirmed the active web server's backend revision and 12B model match the saved live run, and that saved conversational input/code hashes remain current. Student review and understanding of the AI-generated code, source judgments and final presentation remain required.

### December 5, 2026 - General graduation and major requirement context

- Tool: OpenAI Codex. The student reported a generic graduation total followed by an ECE credit-breakdown answer about communication and transfer credit, and clarified that they are testing general questions rather than a personal entry-year plan. Inspected the actual corpus/retrieval, official ECE degree-planning and Pratt requirements pages, and the saved bulletin. The number 34 is supported for both Trinity and Pratt; the reported problem includes omitted scope and an irrelevant/incomplete breakdown, rather than an established numerical error in that total.
- Updated `src/retrieve.py` to derive program acronyms from catalog Program Codes, preserve degree/credential distinctions, prioritize matching general degree-planning resources, focus bounded expansion on requirement sections, and record omitted narrative/sample-plan boundaries separately. Recognized broad graduation questions use whole school credit policies; general major overviews prefer matching non-cohort-specific sources when available. No academic requirement counts or ECE answer templates were encoded. The original MiniLM vectors/corpus, Gemma 3 4B default and inference settings are retained. Added seven synthetic retrieval regressions; all 99 software tests pass. Those tests do not establish answer accuracy. A failed intermediate policy-boundary trial is preserved; corrected it and added the misleading-footer regression before the final v4 run.
- Updated the `src/chat.py` rewrite prompt to preserve the prior graduation-credit goal when the next question names a major. Added `evaluation/degree_breakdown_cases.json` with the reported dialogue, standalone ECE, mechanical-engineering generalization and tutoring/course/private-record controls. The questions and review notes are AI-generated development cases; no reserved evaluation questions were used.
- Preserved original code/rankings and failed prompt/generation experiments in `results/degree-breakdown-*`, `results/archive/development/degree-layout-diagnosis.json`, `results/archive/development/degree-overview-diagnosis.json`, `results/archive/development/degree-html-diagnosis.json`, `results/archive/development/degree-review-diagnosis.json` and `results/archive/development/degree-compact-diagnosis.json`. Attributed inline/file diagnostic drivers under ignored `tmp/check_degree_*.py` called real local models; the HTML-format trial downloaded the official ECE page into ignored `tmp` only and did not change the corpus. Tested shorter/larger evidence sets, source formatting, concise/full-list prompts, a same-model revision pass, and the already-installed Gemma 3 12B. These post-hoc experiments do not isolate a single causal change or establish held-out accuracy. They did not justify promoting a new answer prompt, review pipeline or model default; restored the original `SYSTEM` prompt. Failed attempts remain explicitly recorded.
- Updated retrieval/conversation documentation and README; final source-based outcome review is in `results/degree_breakdown_check.md`. Student review of the AI-produced changes and factual assessment is pending. No model training, fine-tuning, public deployment or personal degree-audit access was added.
- The final v4 seven-turn run completed without runtime errors but retained incomplete ECE answers and a misleading ME breakdown. Did not count these as factual successes. Verified all v4 code/config/data hashes, restored answer implementation, and unchanged default config/corpus/index. Restarted the local Bluebook server with the retrieval changes and checked the page, Ollama readiness and an actual guarded GPA request; this web request performs no Gemma generation. Saved `results/degree-breakdown-verification.json`. A single-overview replay also remained incomplete. No successful full-degree generation claim is made.

### December 5, 2026 - Duke Chapel illustration

- Tool: OpenAI Codex. At the student's request, replaced the generic welcome building with an original, labelled Duke Chapel SVG (`web/static/duke-chapel.svg`), updated the HTML image/alt text and upright sizing. Referenced Duke Chapel's official History & Architecture page (`https://chapel.duke.edu/about-chapel/history-architecture/`) and a temporary facade photo (`https://i.pinimg.com/originals/16/89/fd/1689fd7400dfca5cbdb203caeff5154d.jpg`) for visual proportions. The photo was not included in the app; this is an original stylized illustration, not a copied Duke logo. The SVG has an AI attribution comment. No ML behavior changed. Verified the served asset and desktop rendering.

### December 5, 2026 - Front-page headline revision

- Tool: OpenAI Codex. Following the student's copy feedback, replaced the Bluebook welcome headline with "Your guide to Duke." in `web/templates/index.html`. This is a display-copy change; no model or retrieval behavior changed. Verified the revised headline in the local page response. Earlier screenshots retain the previous copy.

### December 5, 2026 - Bluebook web interface

- Tool: OpenAI Codex, explicitly asked to create an aesthetic web interface. Added `src/web.py`, `web/templates/index.html`, `web/static/app.css`, `web/static/app.js`, `web/static/icons.svg` and `web/static/favicon.svg`. AI-generated code/assets have attribution comments. Designed the Bluebook name/visual identity, Duke-inspired blue/warm-paper palette, Georgia/system typography, original SVG campus illustration, sidebar, starter questions, chat/composer, mobile layout and About dialog. No official Duke logo or external font/image assets were copied.
- The Flask adapter calls the existing `ChatSession.ask` for each tab's random in-memory session. Existing MiniLM/Gemma prompts, source corpus, inference settings and backend chat/retrieval code were unchanged. Added source projection, citation-to-card links, duplicate-card grouping with all passage labels/excerpts, dates/cohort/PDF metadata, follow-up interpretation, copy, reset, loading, errors and retry. It does not claim verified factual answers or expose fabricated model-confidence scores.
- Added bounded/expiring sessions, serialized inference, loopback-only launch, request size/format checks, same-origin browser-write checks and safe DOM/HTTPS-link rendering. UI and API behavior were checked with `tests/test_web.py` (nine new tests) and opt-in `tests/browser_web_check.py`. All 92 software tests pass. The browser checker uses recorded-answer/error network fixtures only for presentation/interaction checks; the production app has no fake-answer mode.
- Installed Flask 3.1.3 plus blinker 1.9.0, itsdangerous 2.2.0 and Werkzeug 3.1.9 in the project environment; added Flask to requirements and updated the lockfile, verifying all prior dependency versions were retained. Consulted official Flask installation/testing documentation (`https://flask.palletsprojects.com/en/stable/installation/`, `https://flask.palletsprojects.com/en/stable/testing/`). The Sites cloud tools do not provide a suitable runtime for this local Python/Ollama setup, so the interface is a local Flask app.
- Native browser-control startup failed with the Windows sandbox logon error. Used Playwright 1.65.3 and greenlet 3.5.6 isolated under ignored `tmp/web-qa`, with installed Chrome/headless temporary profiles. Those QA helpers are not runtime app dependencies. Consulted official Playwright browser/screenshot documentation. Preserved desktop/mobile screenshots and fixture/live check records under `results/web/`; the live check completed a real Gemma tutoring answer and a real private-GPA abstention. Later cosmetic spacing/focus refinements were rechecked separately without re-running inference or claiming new accuracy.
- Updated README, SETUP, `docs/web_interface.md`, conversation/rubric notes and `results/web_interface_check.md`. Local server runs at loopback port 8000. No public deployment, remote inference, saved-chat database, account system, model training or fine-tuning was added. Grader-accessible hosted deployment and video/model-understanding work remain outstanding; the 10-point deployed-app rubric item is not automatically earned by local UI styling. Student review remains pending.

### December 5, 2026 - Retrieval resource reuse

- Tool: OpenAI Codex, asked to fix repeated per-turn retrieval loading. Added a bounded process-local resource cache in `src/retrieve.py` for the MiniLM instance, parsed chunk metadata and NumPy embedding matrix. Resources load on first ordinary retrieval and are reused across later turns, including after `/clear`. No question, generated answer, student profile or conversation history is stored in this cache.
- Cache keys include resolved paths and file timestamps/sizes. Changed files trigger reloading and the original full chunk-hash validation; concurrent changes during loading/query handling raise an error. Failed initialization is not cached. Existing single-question/chat callers use the same `search` signature. No corpus, embedding values, ranking settings, Gemma configuration, model prompt or answer/citation code was changed.
- Added four substantive regression tests in `tests/test_retrieve.py`: load once but encode each question, stale-chunk rejection and recovery, valid index replacement, and a source change while encoding. Updated README, setup and retrieval/conversation documentation. The code has attribution comments. Real retrieval-only timing/prompt checks use an attributed inline Python driver and are saved in `results/retrieval_resource_reuse.json`; interpretation is in `results/retrieval_resource_reuse.md`. These checks do not run Gemma or establish better factual accuracy; student review remains pending.
- Final verification: all 83 tests pass. Real retrieval recorded 89.4746s including first-use setup, followed by 2.1839s and 2.1648s with reused resources (one cache miss/two hits). All three cases produced the same answer-model messages as their preceding saved examples. Timings exclude Gemma generation and are not an old-versus-new end-to-end speedup claim. Code/config/data hashes accompany the artifact; no corpus rebuild, model training or reserved evaluation was performed.

### December 4, 2026 - Tutoring signup evidence repair

- Tool: OpenAI Codex. The student supplied signup answers citing an unrelated certificate form and BME handbook, including incorrectly attributed ARC contact details. Inspected real dense rankings and the official ARC overview/Getting Started pages. Added `data/tutoring_signup_seeds.json`, downloaded full HTML and link-retaining source text, updated the manifest, source inventory and setup. Duke authored the source content; the source title, collection configuration and code/check drivers were AI-assisted.
- Adding the full page alone still retrieved its separate Study Connect instructions and produced a wrong signup process. Implemented optional `exclude_selector` in `src/collect_resources.py` and a regression test so the curated tutoring source excludes the Study Connect accordion while retaining Peer Tutoring/SAGE signup, eligibility, waitlist and attendance instructions. Complete HTML remains saved. The before-separation snapshot is preserved in `results/tutoring_signup_snapshot_before_sections.json`.
- Added general BM25 title/text scoring and reciprocal-rank fusion with MiniLM in `src/retrieve.py`, using fixed k1=1.2, b=.75 and RRF constant 60. Existing exact-course/program priorities, known-cohort filtering and evidence caps remain. Original cosine scores remain auditable alongside lexical/fusion scores. This is ordinary RAG retrieval, with no per-question answer templates, new policy engine, model-weight changes, new model download or language-model prompt change.
- Preserved baseline and failed intermediate outputs under `results/tutoring-*`; the previous dense retrieval implementation is saved as `results/archive/development/tutoring_dense_retrieve.py.txt`. Used attributed inline Python drivers for query-ranking comparisons, real local Gemma inference, code/data hashes and checks. Regenerated the changed source with the existing `build_chunks`/`fit_token_budget` functions, preserving all 17,473 other chunks. The final corpus has 8,600 source records and 17,480 chunks. The final index reused 17,475 vectors and encoded five distinct changed texts.
- Added two retrieval regressions (title-bearing service window vs semantic distractor; no-keyword fallback) and one extraction-boundary regression. All 79 software tests passed. Real-output review, remaining failures and comparison limits are documented in `results/tutoring_signup_fix.md`. No reserved questions were used. The earlier top-k sweep used the preceding ranking/corpus and does not establish an optimal k for this revised pipeline; k=3 is carried forward.
- Final seven-case real-model run is `results/tutoring-signup-final.json`. Both reported signup phrasings now cite ARC and give Penji/Duke-email access with the enrolled-course condition, while detailed steps remain incomplete. The enroll-paraphrase still fails to give the booking route; other limits are preserved in the report. Verified all final code/config/data hashes, HTML/text hashes, source section exclusion, 8,600-record/17,480-chunk counts and index consistency. The answer prompt/code/config remain unchanged; metadata and source/ranking changes jointly affect outcomes, so no isolated causal or held-out accuracy claim is made.

### December 4, 2026 - Subjectless follow-up regression

- Tool: OpenAI Codex. The student reported that `Where can I get free tutoring?` followed by `How do I sign up?` unnecessarily requested clarification. Expanded `src/chat.py` rewrite instructions to inherit the most recent clear topic for subjectless signup/cost/location/booking questions, scan past subjectless clarification turns, and preserve explicit topic changes. No hardcoded tutoring response or factual answer was added; generation/retrieval code and model settings remain unchanged.
- Added `evaluation/chat_implicit_followup.json` with the exact reported dialogue and a two-service ambiguity control. Saved the preceding chat code in `results/archive/development/chat_smoke_v2_chat.py.txt` so earlier experiment hashes remain auditable. Reran all 76 software tests successfully; real-model regression results and their limits are in `results/conversation_check.md`. Updated `docs/conversation.md`. Earlier output checks and the failed user example informed this prompt revision; this is development testing, not held-out evidence.
- The initial expanded instructions still clarified unnecessarily (`results/chat_implicit_followup.json`); simply adding more examples also failed seven direct rewrite checks (`results/chat_rewrite_regression_v2.json`). Simplified the prompt to state a clear topic-continuation rule. Seven further local rewrite calls (`results/chat_rewrite_regression_v3.json`) then resolved four tutoring phrasings, preserved the NetID topic change and personal-GPA intent, and retained clarification for two explicit service topics. One paraphrase omitted the earlier word "free", so topic resolution is not presented as perfect qualifier preservation. Inline Python check drivers were AI-generated with attribution comments; they called the real `rewrite_question` function, saved inputs/outputs and chat-code hashes, and made no retrieval/answer calls. Failed intermediate chat code snapshots are `results/archive/development/chat_implicit_followup_v1_chat.py.txt` and `results/archive/development/chat_rewrite_regression_v2_chat.py.txt`.
- Final full-chat checks (`results/chat_implicit_followup_fixed.json`) completed four turns: the exact subjectless tutoring signup question resolves correctly and the two-service control still clarifies. The tutoring answer remains incomplete (ARC services rather than signup instructions); no factual-answer improvement is claimed. All recorded run hashes match; the original `answer.py` is unchanged; all 76 software tests pass after the final prompt revision. Existing chats must be restarted to load updated code.

### December 4, 2026 - Terminal conversation

- Tool: OpenAI Codex, requested to implement the planned multi-turn step. Added `src/chat.py` with an in-memory session, terminal loop, `/history`, `/clear`, `/exit`, and local Gemma standalone-question rewriting. At most three turns and 4,000 characters of question context are used. The original/resolved question remain separate; prior assistant answers are excluded from both rewriting context and factual evidence. Existing `src/answer.py`, default answer prompt, source corpus and index were not changed.
- The rewriter uses JSON structure checks, limited query/output sizes, explicit topic-change and personal-record instructions, and clarification when the subject is ambiguous. The original explicit private-record check precedes rewriting and the existing answer path checks the resolved question. These are limited application safeguards, not a comprehensive privacy or prompt-injection classifier. No chain-of-thought output, training, fine-tuning, hosted API key, or persistent student profile is involved.
- Generated `tests/test_chat.py`, `evaluation/chat_smoke.json`, `src/evaluate_chat.py` and `docs/conversation.md`; updated README, setup and rubric evidence. Ten new synthetic software tests cover question-only context, forwarding to existing RAG, bounded/cleared/isolated state, errors, clarification, malformed rewrites, input bounds and terminal commands. All 76 software tests passed. The actual terminal entry point was also exercised with history/reset/exit and a private-GPA abstention.
- Real-model development checks are separate from unit tests and reserved questions. The first run (`results/chat_smoke.json`) exposed unnecessary clarification on simple references and a rejected course answer. Its chat code is preserved in `results/archive/development/chat_smoke_v1_chat.py.txt`. Refined the rewrite prompt with explicit intent-versus-answerability instructions and examples derived from those failures; reran the same cases in `results/chat_smoke_v2.json`. This is development feedback, not independent held-out evaluation. See `results/conversation_check.md` for review, remaining failures and final validation.
- Added `evaluation/chat_extra_smoke.json` and the runner's `--cases` option to check four additional turns with follow-up wording absent from the rewrite examples. Both follow-up subjects resolved correctly; the generated answers reversed an ECE prerequisite and substituted Career Center booking for presentation support. Those factual failures remain preserved and are not counted as QA success. The original evaluation runner is saved in `results/archive/development/chat_smoke_v1_evaluate_chat.py.txt`. Final tests remain 76/76; saved run hashes were checked against current code or the preserved earlier snapshots. Student confirmation of the provisional source-based output review is pending.

### November 27, 2026 — Initial project scaffold

- Tool: OpenAI Codex.
- Assistance: created the project folder structure, `.gitkeep` placeholders, README outline, and this attribution log at the student's request.
- Affected files: `README.md`, `ATTRIBUTION.md`, and the `.gitkeep` files in the project folders listed in the README.
- Code generated: none. This step adds documentation and empty directory placeholders only.
- Validation: checked that the planned folders and documentation files were created. Student review is pending.

### November 27, 2026 - Implementation step 1: source ingestion

- Tool: OpenAI Codex.
- Assistance: implemented a Python standard-library pipeline for loading reviewed local text, validating source metadata, splitting text into overlapping word windows, and writing JSONL chunks with citation metadata.
- Affected files: `src/ingest.py`, `tests/test_ingest.py`, `.gitignore`, `data/sources.json`, `docs/source_collection.md`, `README.md`, and this log.
- Code attribution: comments in the Python files and `.gitignore` point to this entry. The source inventory is an empty JSON list, with no generated policy claims.
- Checks added: overlap and end-of-text behavior, whitespace normalization, invalid chunk options, citation metadata retention, deceptive or insecure URL rejection, and file path containment. Tests use synthetic text only.
- Verification: reviewed the generated files. Execution of Python tests and CLI is pending because `py --version` reports `No installed Python found!` in this environment. No tests are claimed to have passed.
- Student review and modifications: pending. The student should review the functions and run the documented commands after selecting an installed interpreter.

### November 27, 2026 - Source collection step

- Tool: OpenAI Codex.
- Assistance: inspected the supplied Duke URLs, selected Academic Resources and two individual ECE course pages, and downloaded and mechanically extracted their text. No AI-written policy summaries were used as source text.
- Files: `src/collect_sources.ps1`, three `.txt` files in `data/raw/`, `data/sources.json`, `docs/source_inventory.md`, `README.md`, and this log. The collector includes an AI attribution comment.
- Source attribution: original Duke page titles and URLs are recorded in `data/sources.json` and the source inventory. Text remains Duke-authored content.
- Verification: downloaded three documents, inspected extracted content, and removed course-page navigation mistakenly included by the initial extraction marker. Chunk generation is pending in the student's terminal; Python is available there but not in the agent environment.
- Earlier ingestion tests: the student reported both tests passing with Python 3.14.2. This updates the earlier pending execution status; student conceptual review remains their responsibility.
- Scope: the bulletin outline and catalog directory are discovery references. Detailed grading and registration policies have not been ingested.

### November 27, 2026 - Ingestion execution

- Tool: OpenAI Codex.
- Assistance: ran `python src/ingest.py` and `python -m unittest discover -s tests -v` using the student's installed Python outside the sandbox.
- Results: generated four chunks from the three registered Duke documents; both ingestion tests passed. Verified that all four output records contain source URLs, access dates, and nonempty text.
- Output: `data/processed/chunks.jsonl` (generated data, ignored by Git). This supersedes the earlier pending chunk-generation status.

### November 27, 2026 - Embedding retrieval step

- Tool: OpenAI Codex.
- Assistance: implemented configurable local pretrained embedding retrieval, cosine ranking, citation display, source-file fingerprint checks, and input-token length checks.
- Files: `src/retrieve.py`, `requirements.txt`, `docs/retrieval.md`, `README.md`, and this log. Generated code includes an attribution comment.
- External model: `sentence-transformers/all-MiniLM-L6-v2`; see its Hugging Face model card linked in `docs/retrieval.md`. Used without training or fine-tuning.
- Model selection: chosen as a small CPU-friendly semantic-search baseline, not selected through a benchmark or claimed as state of the art.
- Additional affected files: `tests/test_retrieve.py`, `requirements-lock.txt`, and `results/retrieval_smoke_check.md`.
- Execution and validation: created `.venv`, installed dependencies, downloaded the pretrained model, built the four-chunk embedding index, and ran three real-model development searches. All five unit tests passed. The two answerable questions returned supporting evidence at rank one; the unsupported grading-policy question returned unrelated evidence. Details and limitations are recorded in `results/retrieval_smoke_check.md`.

### November 27, 2026 - Local Gemma RAG step

- Tool: OpenAI Codex.
- Assistance: implemented single-question retrieval-augmented answer generation with a local Ollama HTTP endpoint, Gemma 3 4B configuration, evidence-only prompting, citation-ID validation, explicit insufficient-evidence responses, CLI error handling, timing, and optional JSON run records.
- Files: `src/answer.py`, `tests/test_answer.py`, `models/gemma3.json`, `models/README.md`, `SETUP.md`, `README.md`, this log, and the `videos/` placeholder. Python files contain AI attribution comments. Configuration attribution is documented in `models/README.md` because JSON has no comments.
- External resources: Google's pretrained Gemma 3 4B via Ollama; model package, terms, and runner links are in `models/README.md`. Implementation consulted official Ollama Windows and `/api/chat` documentation. Python standard-library HTTP client is used without a new Python dependency. The student requested Gemma; no fine-tuning is performed.
- Validation: installed Ollama 0.40.18 and downloaded `gemma3:4b`; recorded its exact digest in `results/gemma_environment.json`. All ten automated tests passed. Three real-model checks produced two supported cited answers and one insufficient-evidence response; manually reviewed against retrieved text. Full outputs and timings are saved under `results/gemma_*.json`, with interpretation in `results/gemma_smoke_check.md`.
- Debugging: the first model load/warm-up exceeded the initial 180-second client timeout. Increased the configurable timeout to 600 seconds and separated timeout errors from connection errors. Reran all three real-model checks successfully after loading. No model training or fine-tuning was performed.
- Additional generated artifacts: `results/gemma_smoke_check.md` and the four Gemma JSON environment/run records. Student understanding and final review remain pending.

### November 27, 2026 - Bulletin expansion step

- Tool: OpenAI Codex; PDF skill used to extract and visually review the official bulletin.
- Assistance: inspected the seven supplied bulletin URLs; plain HTML returned outlines rather than full tabbed policy bodies. Investigated embedded metadata, then used the official PDF linked by Duke. Implemented bounded section extraction with original landing-page URLs, PDF page links, academic year, cached download date, and PDF SHA-256 provenance.
- Code/configuration: `src/collect_bulletin.py`, `src/collect_sources.ps1`, `src/ingest.py`, `src/answer.py`, `tests/test_collect_bulletin.py`, `tests/test_ingest.py`, `requirements.txt`, `requirements-lock.txt`, and `.gitignore`. Updated documentation and source inventory. Generated code is marked with AI attribution comments; this entry also covers modifications to earlier AI-generated files.
- Source data: official 2026-27 Duke Undergraduate Instruction Bulletin PDF, 26 page-based selected-section text files, expanded `data/sources.json`, and `docs/bulletin_snapshot.json`. Duke authored the source text; no AI-written policy summaries were substituted. Original PDF and page/section provenance are recorded in the manifest and snapshot report.
- Debugging: fixed Windows timezone-data availability, removed repeated PDF headers/footers, and preserved neighboring-section boundaries and cross-page continuation. The initial 200-word windows exceeded MiniLM's token limit (295 tokens in one observed chunk); changed ingestion defaults to 120 words with 24-word overlap, then rebuilt successfully without silent truncation. Preserved the three original HTML source records and prevented their collector from erasing the expanded inventory.
- Verification: visually inspected representative rendered pages for all seven sections; generated 199 chunks from 29 source records; all 12 automated tests passed, including PDF provenance assertions. PowerShell collector syntax passed. Four real-model development checks are saved in `results/expanded_*.json` and discussed in `results/bulletin_expansion_check.md`: supported S/U deadline and course answers, an appropriate private-record refusal, and a tutoring answer missing explicit confirmation of free service. This is not a benchmark or held-out evaluation.
- Additional libraries: [pypdf](https://pypdf.readthedocs.io/) for extraction, [PyMuPDF](https://pymupdf.readthedocs.io/) for optional rendering QA, and [tzdata](https://pypi.org/project/tzdata/) for Windows timezone data. Exact installed versions are recorded in the updated dependency lock. Final corpus review and evaluation-label validation by the student remain pending.

### November 27, 2026 - Resource expansion step

- Tool: OpenAI Codex.
- Assistance: searched official Duke sites, curated 17 support/advising/planning pages, and implemented main-content HTML collection with table-row preservation, origin checks, content guards, source hashes, and inventory merging. Added `data/resource_seeds.json`, `src/collect_resources.py`, `tests/test_collect_resources.py`, and `docs/resource_snapshot.json`; updated dependencies and source records. HTML parsing uses [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/).
- Source text remains publisher-authored, with no AI-written policy summaries substituted. Hours, signup windows, and course lists are dated snapshots. Mixed student/employee/visitor or undergraduate/graduate applicability must be preserved.

### November 27, 2026 - Full catalog expansion step

- Tool: OpenAI Codex; PDF skill used for extraction and visual QA.
- Assistance: expanded from seven sections to all 3,540 content pages of the official 3,546-page 2026-27 bulletin, excluding cover/contents. Added `src/collect_catalog.py`, `src/audit_coverage.py`, corresponding extraction tests, `docs/catalog_snapshot.json`, and `docs/program_coverage.json`. Generated 7,881 page/entity records and detected 156 distinct program codes. These counts describe extraction, not verified answer accuracy or exhaustive departmental-guide coverage.
- Debugging: the PDF's object order placed several course headings before their descriptions. Used font-based entity boundaries, spatially sorted clipped text, and continuation context so neighboring courses/programs are not mixed. Visually inspected program/minor and course pages; added synthetic regression tests for this specific failure.
- Scale changes: bounded PyTorch CPU threads, enabled index progress reporting and reuse of unchanged-text embeddings for the same model identifier, and checked corpus fingerprints before publishing an index. Use `--fresh` if weights change under the same model name. An intermediate build was stopped before the final ECE-inclusive build.
- Long PDF form fields produced an observed 1,548-token word window. Added fast-tokenizer offset-based splitting to fit MiniLM's 256-token budget without truncating source text, retaining overlap and metadata. Implementation consulted [Hugging Face tokenizer documentation](https://huggingface.co/docs/transformers/main_classes/tokenizer). Added token-fitting and index-consistency tests.
- Affected earlier files include `src/ingest.py`, `src/retrieve.py`, `tests/test_ingest.py`, and `tests/test_retrieve.py`. Nineteen automated tests passed before the subsequent discovery work; real-model expanded-catalog checks are pending.

### November 27, 2026 - Departmental resources step

- Tool: OpenAI Codex.
- Assistance: located official ECE planning pages and their anonymously downloadable Duke Box documents. Added `src/collect_departmental.py`, three verified PDF documents (two handbooks and the current checksheet), 90 page-based source records, and `docs/departmental_snapshot.json`. No login, session credentials, or access-control bypass was used.
- Verified editions: 2026-27 v1.1 handbook for Fall 2025 entrants onward; 2025-26 v1.0 handbook for Summer 2025 entrants and earlier; 2026-27 v1.0 checksheet for Fall 2025 onward. An additionally downloaded 2023 checksheet was inspected but excluded from active retrieval as archival. Source URLs, cohort labels, and hashes are in the snapshot report. PDF skill used to inspect rendered covers/checksheets.
- Updated `src/answer.py` to pass cohort/scope metadata and instruct the model not to combine incompatible cohort requirements. This is a prompt safeguard, not a validated guarantee or deterministic cohort filter.

### November 27, 2026 - Program guide discovery step

- Tool: OpenAI Codex.
- Assistance: derived official departmental starting URLs from every detected bulletin program code and implemented bounded discovery of public requirements pages, checklists, and handbooks in `src/collect_program_guides.py`. Every attempted source and failure is recorded; collected guides are marked as requiring manual edition/cohort review. This is not an exhaustive handbook audit and must not be described as one.
- Discovery limits: 124 initial unique starting URLs for 156 detected program codes; three rounds (maximum depth two), bounded HTML/PDF follow-ups and download size, at most four concurrent public requests. Initial pass attempted 381 URLs and collected 803 candidate page/source records. Researched seven correction/addition starting URLs in `data/program_guide_overrides.json` and ran a targeted second pass. No private student data or authenticated pages were accessed.
- Debugging/curation: Nicholas School program requirements were rendered outside a short main tag; added an explicit program-panel extraction rule and regression test. Corrected stale Chemistry and Technology Policy links and supplied a missing CS AI-minor starting URL. The Science and the Public/Science & Technology: Policy & Practice naming discrepancy remains flagged, not treated as an established equivalence. Excluded duplicate records, proposal-only text, news, and superseded ECE handbooks from active retrieval; retained downloads and discovery history for review.
- Generated/updated artifacts include `data/raw/program_guides/`, `docs/program_guide_discovery.json`, `docs/program_coverage.json`, `docs/program_coverage.md`, `tests/test_program_guides.py`, `src/check_catalog_answers.py`, and the current inventory/setup documentation. Added retrieved passages to JSON answer run records for citation/error analysis. Refreshed the dependency lock.
- Current corpus: 8,580 active source records and 17,279 chunks. The index reused 13,901 vectors and encoded 3,362 distinct newly added texts. Twenty-three automated tests passed. Most departmental guides still need manual edition/cohort review, and held-out evaluation is not yet implemented. Real-model development checks are in progress.

### November 27, 2026 - Expanded-corpus validation and scope fixes

- Tool: OpenAI Codex.
- Assistance: ran six real-model development examples and preserved full retrieved passages and outputs in `results/catalog_answer_checks.json`. Manually checked the cited evidence. Found incomplete Creative Writing minor details, a personal-GPA response that substituted lookup instructions, and an earlier-cohort ECE handbook misselection.
- Prompt reinforcement did not fix the GPA response. Added a narrow public-data scope guard in `src/answer.py` and tests distinguishing actual personal-record requests from general policies/lookup instructions. Guarded GPA and personal-audit checks now abstain before retrieval/generation. This is not a comprehensive classifier.
- Added `src/scope.py`, entry-term parsing and explicit cohort-conflict filtering in retrieval, and tests. Filtering alone did not fix the ECE selection because a mixed-cohort webpage remained. Added metadata-based routing for explicit ECE handbook-selection questions to the verified applicable cover; both cohort checks passed without calling Gemma. Historical failed model/filter outputs were retained, not relabeled as successful generations.
- Fixed grouped-citation handling so all IDs in forms such as `[1, 3]` are validated and resolved. Added `tests/test_scope.py` and updated `tests/test_answer.py`; generated code remains attributed at file level. Updated README, SETUP, inventory, and retrieval documentation. Fixed curation idempotency so a repeated pass cannot delete retained original records; added an integration regression fixture. Final execution: all 31 automated tests passed; repeated curation preserved all 8,580 active records and stable exclusion counts.
- Evidence and limitations are in `results/catalog_resource_check.md` and the named JSON run records. Most non-ECE guide editions remain unverified; no held-out accuracy claim or fine-tuning claim is made.

## Template for future code contributions

### December 4, 2026 - Retrieval hyperparameter tuning

- Tool: OpenAI Codex, explicitly requested to implement a 5-point tuning candidate in place of a 3-point planned claim. Added `evaluation/retrieval_tuning_plan.json`, `src/tune_retrieval.py`, tuning tests and protocol/results docs. The plan predeclares k=3/5/8, sixteen development/validation IDs, controls and selection rule. The five reserved questions and four deterministic guard/handbook cases are excluded. This is inference-system hyperparameter tuning, not fine-tuning.
- Ran 48 genuine generation attempts with identical corpus/index, query scores, baseline prompt, MiniLM, Gemma 3 4B and inference options; configuration order rotates. All model-input hashes are distinct and actual evidence bundle counts match requested k. Saved passages, errors, timings, token counts, old provisional references, code/config/data hashes and original run-script snapshot. No test-reference answers were passed to the model.
- Reviewed all outputs against the existing source notes and passages, labeling scores as provisional AI review pending student confirmation. Full answer counts were 4/13, 3/13 and 2/13; all settings correctly abstained on three unanswerable questions; k=8 had two unfinished-generation errors. Retained k=3 explicitly, without claiming improvement over the previous default. Results and blank/filled score sheets are preserved; no reserved-set result or guaranteed rubric score is claimed.
- Added config/CLI top-k precedence to answer/evaluation and generation token/load metadata for audit. The summarizer refuses incomplete grids/reviews, duplicate/unattributed scores and successful scores for failures. Scoring validations were hardened after the sweep without changing its inputs or selection rule; separate scoring-code/review hashes identify that stage.
- Rubric plan now proposes tuning (5) instead of modular-code design (3), retaining at most fifteen candidates; course-staff eligibility/non-overlap still applies. Model-understanding/video and other existing todos remain. No policy-engine, data expansion, UI or multi-turn work was added here. Generated code has file/nearby attribution comments.
- Final verification: all 66 software tests pass, including config/CLI precedence and incomplete-review rejection. All 48 saved cases are development cases with the requested bundle counts; frozen-input hashes, original run-script snapshot, scoring-code hash and reviewed-score hash match. Recorded completed-generation prompt lengths range from 868 to 2,738 tokens, below the 4,096 context setting; failed generations do not report token counts.

### December 4, 2026 - Campus resources expansion

- Tool: OpenAI Codex; explicitly requested to find websites and add more RAG data. Researched only public official Duke sources for career/support/campus-service gaps. Added `data/campus_resource_seeds.json`, 19 HTML/text snapshot pairs, and `docs/campus_resource_snapshot.json` (final/requested URLs, access dates and byte hashes). One ARC candidate failed substantive-content validation and remains disabled with an explicit reason. No logins, private data, messages or form submissions.
- Extended `src/collect_resources.py` with explicit seed/report options, selected article extraction, optional preserved action links, disabled-seed handling, raw-byte HTML storage and JavaScript-placeholder filtering. CareerHub's article selector avoids unrelated navigation. Fixed Windows newline conversion so actual saved bytes match snapshot hashes. Old source records were retained and earlier snapshots were not refreshed. Added a meaningful extraction/link/template test; all 58 tests passed before final byte-write verification.
- Added `src/check_campus_resources.py`: eight development target-source routing checks, optional frozen-passage Gemma smoke answers and a live-arrival probe. Eight expected-source hits at top3 were observed; eight service questions produced answers, and the live C1 arrival question abstained. This is not a held-out score or evidence that all answers are complete; equipment/library answers still show presentation limitations. No reserved questions used and no prompt/model/config/rule-engine changes.
- Rebuilt ordinary RAG chunks/index, reusing the original 17,279 vectors. Final cleaned expansion contributes 194 chunks (17,473 total) across 8,599 source records. A temporary attributed helper in `tmp/refresh_campus_chunks.py` reused the existing chunk/token-fitting functions to refresh only these additions after cleanup; the documented standard full-ingestion commands remain valid. Kept token-budget checks and index consistency validation.
- Updated source inventory/setup/README and `docs/campus_resources.md`; smoke outputs are in `results/campus_resource_retrieval.json` and `results/campus_resource_answers.json`. Scope notes distinguish undergraduate/graduate eligibility and dated snapshots from live availability. Website facts remain Duke-authored; collection/extraction/checking code is AI-generated and attributed in code comments. No new UI, multi-turn feature, fine-tuning or hosted inference was introduced.
- Final verification: all 19 saved HTML/text pairs match their recorded byte hashes; processed chunks match the embedding index and saved retrieval-check index hash; all 58 tests passed. Final counts are 8,599 source records, 17,473 chunks and 362 distinct URL strings after removing trailing slashes. Existing model settings and ordinary-RAG default remain unchanged.

### November 28, 2026 - RAG restoration and rubric review

- Tool: OpenAI Codex, explicitly requested after the student identified scope drift.
- Restored `models/gemma3.json` to ordinary MiniLM retrieval + Gemma 3 4B generation by removing the structured routing/rendering flags. Kept the prior private-record and verified-handbook safeguards distinct. Optional experiment configs/results are retained; no new policy-engine features or models were added.
- Updated README, setup, model/evaluation documentation and experiment status to reflect the restored default. Changed `src/check_rendered.py` to select its explicit experiment config, so rerunning that archived experiment cannot silently change ordinary-RAG evaluation. Existing code attribution comments identify this change.
- The main evaluator now includes rule-engine artifact hashes only when its config explicitly enables that experiment; ordinary-RAG evaluation does not require optional structured data.
- Reread both original uploaded course documents. Added `docs/rubric_alignment.md` with exact category caps, selection/non-overlap rules, candidate evidence, unfinished deliverables and cautions against claiming training/API/architecture or deterministic-model gains not demonstrated. This is a planning audit, not a guaranteed grade. Multi-turn, UI, reference validation and student understanding are the next priorities; no implementation of those features was started here.
- Validation: all 57 existing tests passed after restoration. A real default CLI question used `embedding_retrieval`, model `gemma3:4b` and positive generation time, with its record in `results/restored_rag_smoke.json`. Confirmed default config matches the ordinary-RAG comparison config; optional renderer results were not relabeled as main model accuracy.

### November 28, 2026 - Deterministic rule rendering

- Tool: OpenAI Codex, explicitly requested to retain academic qualifications through a reusable source-derived formatter. Added `src/render_rules.py`, typed structured evidence, source-derived minor-prerequisite metadata, bounded CS source-list difference detection, and renderer routing in `src/answer.py`. The default now renders the existing six-course/one-program pilot; uncovered topics retain RAG. No model weights, embedding model or training changed.
- Added renderer/integration tests and `src/check_rendered.py`; saved separate `gemma3-rag.json` and `gemma3-structured-rag.json` configs for old generation paths. Rebuilt the structured artifact after seed/type changes. Source data, alternatives, qualifiers and scope drive reusable formatting; no benchmark-answer strings are selected by question ID. Unknown types/operators and incompatible program years fail closed.
- All 57 software tests passed. Seven existing development cases were rendered through the default app with model null and zero generation time. Provisional AI review scored 7/7 against their source-derived checks, versus 4/7 for each copied historical generated arm. These are deterministic source-card successes, not improved Gemma quality, independent student verification or held-out accuracy. Two correct results explicitly remain partial guidance. Source-list differences are disclosed rather than resolved or silently merged.
- New docs/review are `docs/rule_rendering.md`, `results/rule_rendering.md`, and `results/evaluation/structured-rendering/`. Existing downloads/index and prior run artifacts retained. Code comments identify AI assistance; generated data/curation and source-authored content remain distinct. Source accuracy, parser correctness, cohort applicability and expansion beyond the pilot still need review.
- Updated the main evaluation runner to hash the renderer, structured compiler, seeds and artifact; updated the scoring guide to separate deterministic source-card results from generation. The normal default CLI was checked for the ECE scope warning and complete source-derived CS checklist. No reserved questions or new whole-corpus accuracy estimate were used.

### November 28, 2026 - Structured evidence pilot

- Tool: OpenAI Codex, explicitly requested to preserve source structure for ECE prerequisites and one major. Applied the PDF skill to visually inspect bulletin pages 82-83; source PDF was not changed. Read saved official ECE course fields, ECE-minor planning guidance and CS departmental grouping statements.
- Added `src/structured.py`, `data/structured_pilot_seeds.json`, generated `data/structured/pilot.json`, `models/gemma3-structured.json`, opt-in routing in `src/answer.py`, `tests/test_structured.py` and app integration test. Parser retains bullet trees/line spans, qualifiers, explicit prerequisite/corequisite labels, source hashes and scoped missing-field evidence. Top-level CS section operators are curator-specified and source checked, not automatically inferred for arbitrary programs. No canned benchmark answers or model training.
- Added `src/check_structured.py` and seven development checks in `evaluation/structured_pilot_questions.json`. Same Gemma 3 4B, baseline prompt and inference options. Original course sources, embedding chunks/index and defaults unchanged. First combined CS passage failed citation validation; preserved the run and retried separate section citations using unchanged saved baselines. Final strict full-answer count stayed 4/7; core direction/relevance improved, but scope and completeness errors remain. Kept the pilot opt-in. AI reviews are provisional, not independent student verification; reserved questions untouched.
- Added model-free evidence inspection and documentation in `docs/structured_pilot.md` / `results/structured_pilot.md`. All 48 tests passed. Historical and final snapshots, per-case scores, failures and metadata are saved under the structured-pilot result directories. All generated source code has attribution comments; Duke-authored content is distinguished from AI-derived curation and normalization.
- Final check separates prerequisite-only 'before' from prerequisite/corequisite 'before or alongside', reruns all seven structured arms with unchanged saved baselines, and preserves exact matching compiler/artifact snapshots under `structured-pilot-final`. Strict success remains 4/7. Verified original index/chunks unchanged and ran the normal answer CLI with the opt-in config successfully; app smoke JSON is saved. No claim that scope caveats or every degree condition are reliably preserved by generation.

### November 28, 2026 - Local generator comparison

- Tool: OpenAI Codex, explicitly requested after prompt experiments.
- Checked available disk/RAM/GPU and official Gemma 3/Ollama model information; selected quantized Gemma 3 12B as a same-family capacity comparison against existing Gemma 3 4B, not a claim of newest/SOTA model. Download uses the user's local Ollama cache; no hosted key or training is involved.
- Added `--model` to `src/evaluate_prompt.py`, preserving baseline prompt/evidence/inference options, and `models/gemma3-12b.json` as a separate opt-in application configuration. Extended the replay test to check generator override forwarding. Main default model is unchanged while comparison is pending. Model results and local fit must be measured rather than assumed.
- Downloaded and checksum-verified Gemma 3 12B using local Ollama, unloaded the 4B model for fit testing and successfully warmed 12B. Recorded installed digests, memory placement and warm-up results. Replayed sixteen model-handled development cases and labeled four copied deterministic cases; all twenty evidence sets match baseline.
- Reviewed outputs using unchanged provisional reference summaries. Strict full-answer success stayed at 6/15; correct-claims and supported-citation counts each rose from 10/15 to 11/15. Median saved Ollama response duration rose from 2.466s to 9.045s. No runtime errors; all five expected abstentions passed, with two carried-over guards. Kept the 4B default and made 12B opt-in. All 40 tests passed. Source-logic, completeness and unsupported-citation failures are explicit in `results/generator_comparison.md`; references remain pending student review. No held-out or fine-tuning claim.

### November 28, 2026 - Answer-instruction experiment

- Tool: OpenAI Codex, requested to improve generation after retrieval review.
- Changed only `SYSTEM` instructions in `src/answer.py`: relevant requirement checklists, full condition coverage, exact alternative grouping and prerequisite direction, academic-year source anchoring, conflict disclosure, partial-answer labels and direct relevant support answers. Added an adjacent AI-generation comment and `docs/answering.md`. No benchmark-specific factual answers are embedded in the prompt.
- All 38 existing software tests passed. The controlled development rerun is `results/evaluation/answer-instructions-v1`, compared with `retrieval-v4`; retrieval implementation, corpus, models and model configuration are fixed. Reserved questions remain untouched. This is prompt engineering, not fine-tuning; factual performance requires review of generated outputs and is not established by software tests.
- Completed the first trial and a shorter revision using frozen evidence. Added `src/evaluate_prompt.py`, `tests/test_evaluate_prompt.py`, optional per-run system-prompt override in `src/answer.py`, and prompt snapshots under `models/prompts/`. Replay records baseline/config/prompt hashes, preserves evidence on failures, rejects reserved splits and labels four reused deterministic results. Code includes attribution comments.
- Both trials stayed at 6/15 strict full-answer success; the longer trial introduced two false abstentions and the shorter trial three citation-validation errors plus one false abstention. Restored the previous default rather than promoting either candidate. All 40 software tests passed afterward. Per-case post-hoc AI reviews and the candid decision are in `results/answer_instruction_comparison.md`; references remain pending student confirmation and all original outputs are preserved.

### November 28, 2026 - Retrieval improvements

- Tool: OpenAI Codex, requested after baseline AI review.
- Updated `src/retrieve.py` with normalized exact course-heading priority, named program requirement priority, duplicate direct-course suppression and bounded ordered evidence expansion across compatible program continuation pages. Added evidence-part provenance and context-incomplete flags. Updated `src/answer.py` to expose context/page metadata and print multi-page citation coverage. Added three retrieval tests and `docs/retrieval.md` explanation. AI-generated additions are identified in code comments and here.
- All 36 software tests passed. Same MiniLM index, source corpus and Gemma configuration retained; no fine-tuning. A development rerun is saved separately under `results/evaluation/retrieval-v2`; reserved questions remain untouched. Context bundles contain more words than the prior baseline, so this is a system-change comparison rather than fixed-context retrieval accuracy.
- The first trial retained the original configuration and exposed a response-length failure. Raised `models/gemma3.json` output allowance from 384 to 1,024 tokens, narrowed expansion to exactly matched programs, and added a regression test; all 37 tests passed. The refined rerun uses a separate folder and records this configuration change. Original trial errors are preserved.
- The second trial exposed overly broad source-group deduplication that lost a support-page continuation. Restricted deduplication to expanded bundles, preserved ordinary semantic top-k windows, and added a regression test; all 38 tests passed. Intermediate runs `retrieval-v2` and `retrieval-v3` are retained. Final corrected run is `retrieval-v4`; all reviews are post-hoc AI development reviews, not held-out results.
- Completed all 20 final development questions with no runtime errors. Reviewed final outputs against the same provisional reference notes; saved per-case AI reviews and a comparison in `results/retrieval_improvement.md`. Full evidence coverage increased from 7/15 to 11/15; strict full-answer success from 5/15 to 6/15; all five expected abstentions passed. Includes two deterministic handbook successes and two guarded abstentions; no separate model-quality claim. CS answer correctness regressed despite improved evidence and is explicitly reported. Confirmed corpus/index hashes unchanged; no student-reviewed or held-out claim.

### November 28, 2026 - AI review of baseline evaluation

- Tool: OpenAI Codex, explicitly requested to evaluate the saved run.
- Reviewed all 20 development outputs in `results/evaluation/20261128T023208945170Z` against downloaded official Duke source texts and continuation records. Generated separate `ai_review.json`, `ai_review_scores.csv`, and `AI_REVIEW.md`; preserved original outputs, blank human score sheet, frozen metadata and student-review fields. Reference-source text hashes are recorded in the review JSON.
- This is subjective post-hoc AI review, not independent student verification or blinded gold-reference evaluation. Five of fifteen answerable cases met all three answer-quality criteria; two successes are deterministic handbook lookups. All five expected abstentions passed, including two code guards. Reserved questions were not run, no model was changed, and source conflicts remain flagged. Student confirmation is still required before presenting these as independently verified results.

### November 27, 2026 - Evaluation setup

- Tool: OpenAI Codex.
- Added `src/evaluate.py`, `evaluation/questions.json`, `evaluation/README.md`, and `tests/test_evaluate.py`. AI-generated code is identified in file comments. Questions and review checklists are AI drafts; candidate references are inventory title matches, not verified gold answers.
- Setup separates 20 development questions (including previously inspected examples) from five reserved questions. Runner checkpoints full results/errors, exports blank human score columns, and records configuration and file hashes. It does not automatically judge factual accuracy. Student reference verification and scoring are still required; no evaluation accuracy is claimed.
- Verification: all 33 automated tests passed, including failure preservation and blank-score export; the development question-list CLI passed. No real-model evaluation batch or reserved questions were run during setup.

For each contribution, record:

- Date and AI tool or external source used.
- What assistance was requested and provided.
- Files and functions affected.
- Student changes, review, and verification performed.

Add a nearby code comment identifying AI-generated code and pointing to the corresponding entry here. Follow any more specific course attribution requirements if provided.
