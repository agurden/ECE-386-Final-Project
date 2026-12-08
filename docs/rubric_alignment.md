# Assignment-focused rubric review

Reviewed the two original course documents supplied by the student on November
28, 2026, rather than inferring requirements from the example assistant features.
This is a planning audit, not a course-staff grading decision or a guaranteed score.

December 6 update: Abigail reports staff confirmation on Ed that local hosting
is acceptable, and confirms she already posted her late-submission notice.
Those issues are handled. The model guide, final reserved-case evaluation and
official-template self-assessment draft are prepared; videos remain for December 7.

Sources: the attached **Final Project** dashboard instructions and **Final Project
Handout**, especially Grading, Selection Limits, NLP, Evaluation, Demonstrating
Understanding, Following Directions, and Cohesion. Original local attachments:

- `C:/Users/agurd/.codex/attachments/2564e2f7-e7b4-469c-8fc2-276ab48ca5e0/Pasted text.txt`
- `C:/Users/agurd/.codex/attachments/f9d1f9a6-7990-4baf-88ba-ba34a837b5e1/Pasted text.txt`

## Rules that determine our scope

- Project is scored out of 100, with category caps of **73 ML**, **15 Following
  Directions**, and **15 Cohesion**. Up to 103 total is possible. The 73 is the ML
  cap, not a minimum project score or a guarantee.
- Select at most **15 ML items**. Stackable add-ons count as separate selections.
- Each distinct piece of work can support at most one item, apart from explicitly
  allowed add-ons. Do not claim both tiers of the same item. Evidence must show
  what was actually built and evaluated.
- Training from scratch and fine-tuning are not required. Integration and
  adaptation of pretrained models are legitimate technical engagement.
- The custom-RAG item is **10 points** and requires at least two of: custom
  chunking, embedding-model selection with comparison, reranking, hybrid search.
  A framework RAG integration is a separate lower tier worth 5, not another
  additive claim for the same pipeline.
- Multi-turn conversation with context management/history is **7 points**.
  A deployed functional web app with UI is **10 points**.
- Failed experiments are still useful evidence where the item requires comparison
  or evaluation, but failure alone does not meet an item explicitly requiring
  demonstrated improvement.
- The rubric rewards ML understanding and a coherent project. An ever-larger
  policy rules engine is not the main technical objective of this submission.

## Restored project definition

Build a text-based Duke undergraduate assistant using official downloaded sources,
MiniLM retrieval and local Gemma generation, with citations and evidence limits.
Default `models/gemma3.json` is ordinary RAG with the selected 12B overview/list
profile. `models/gemma3-4b.json` preserves the preceding baseline. Existing private-record guards and the earlier
verified handbook metadata lookup remain separate, documented safeguards.
They must not be presented as language-model reasoning.

Structured evidence/rendering experiments remain available via explicit configs
for comparison; they are not the default, the main project direction, or proof
that model QA accuracy improved. No additional rules-engine expansion is planned.

## Candidate ML self-assessment menu

These fifteen candidates form a planning menu, not earned points. Some are already
supported by implementation; others require completion, clearer evidence or
student explanation. Staff may reject overlapping or insufficiently supported claims.

| Candidate item | Points | Evidence or remaining work |
|---|---:|---|
| Completed individually | 10 | Finish and submit independently; AI assistance must remain attributed |
| Substantial original dataset collection/construction | 10 | Public-source corpus engineering: collectors, provenance, bounded discovery, source inventory; explain that Duke authored the source material |
| Preprocessing addressing two substantive data-quality challenges with impact | 7 | `docs/preprocessing_impact.md`: 197 oversized token windows reduced to zero; same-HTML extraction removes Study Connect contamination while retaining the tutoring route/condition. Input-validity effects are separated from combined QA changes |
| Systematic hyperparameter tuning on validation data | 5 | Controlled top-k 3/5/8 sweep on sixteen development/validation questions; see `results/retrieval_tuning.md`. Student reference confirmation pending |
| At least three prompt designs evaluated | 3 | Baseline plus two controlled instruction variants and saved results; improvement is not required by this item |
| Transformer language-model inference | 3 | Local Gemma integration; explain actual generation and source-conditioning behavior |
| Custom RAG with at least two qualifying components | 10 | Custom chunking and exact-entity priority reranking/hybrid evidence selection; show code and controlled evidence for both |
| Multi-turn context/history system | 7 | Implemented terminal sessions with bounded question history, local standalone-query rewriting, clarification and reset; see `docs/conversation.md`. Review real conversational checks and demonstrate the limitations |
| Functional deployed web application with UI | 10 | Bluebook local web app implemented and checked with live Gemma, isolated sessions and desktop/mobile UI tests; see `docs/web_interface.md`. Abigail reports staff approved local hosting on Ed; public app hosting is not an outstanding course requirement |
| Inference timing/efficiency measurement | 3 | Saved response durations and 4B/12B comparison; distinguish generation from end-to-end time |
| At least three appropriate task metrics | 3 | `results/final_evaluation.md` defines distinct metrics and denominators for the one-shot five-case reserved check; attributed AI review remains for student confirmation |
| Edge-case/OOD behavior analysis | 5 | `docs/edge_cases.md` consolidates private-record, live-data, source-applicability and context-loss cases, separating guards, historical results and current generations |
| Explain pretrained architecture/mechanism beyond surface description | 3 | Guide and comments completed in `docs/model_explanation.md`; **walkthrough still required**. The official draft leaves the fifteenth ML row blank until the video is recorded |
| Evidence-backed ML design tradeoff | 3 | Explain why the earlier isolated model comparison retained 4B, then why the later combined overview-context/layout/12B profile was selected for the targeted ECE flow. Distinguish category coverage from overall accuracy and explain the latency cost; see `results/ece_overview_check.md` |
| Substantive AI-tools account | 3 | ATTRIBUTION.md and comments exist; student should explain generated code, bugs found and changes made |

The nominal menu sums to 85 before the 73-point ML cap. Tuning replaces the
modular-code 3-point selection; the code remains modular. This is **not** an expected
grade: unfinished work, evidence quality and non-overlap rules determine eligible
credit. A whole-project target around 80-85 does not inherently require all 73 ML
points; for example, 55 ML + 15 directions + 15 cohesion = 85 arithmetically.

## Claims we should not make automatically

- Sentence embeddings, derived embedding features, a multi-stage embedding-to-LLM
  pipeline and custom RAG are not four independent claims for the same work.
- Basic preprocessing, comprehensive text preprocessing and the 7-point substantive
  preprocessing pipeline should not all be claimed for identical code.
- The 4B/12B comparison changes model size within one family; it is not evidence
  of comparing distinct architectures. Eligibility for the broader approaches
  comparison item needs careful justification; it is not assumed in the menu.
- An HTTP call to local Ollama alone does not establish the 5-point state-of-the-art
  API-integration claim.
- Inference on a GPU is not training on a GPU. No optimizer, training-curve,
  fine-tuning, LoRA, regularization or custom-classifier-head points are currently
  demonstrated by this inference-only system.
- Development and reserved questions are not by themselves a documented
  train/validation/test split. No claim is made for that item.
- A complete 7-point error-analysis claim needs a visualization as well as failure
  discussion. Current examples/tables are useful but should not be mistaken for
  completed evidence of every analysis item.
- A 7-point ablation needs at least two independent methodological design choices
  and controlled comparisons. Multiple ad hoc changes or only model-size settings
  do not automatically satisfy it. A future chunking-by-ranking study could be
  relevant, but it has not been completed.
- The 5-point improvement-iterations item explicitly asks how performance improved.
  Negative prompt/model experiments should not be relabeled as successful
  improvements. Source-card successes are deterministic and remain separate.

## Following Directions and Cohesion

Required repository organization, README section order, SETUP, dependencies and
attribution exist. The final submission still needs a public GitHub/GitLab link,
the final review/submission of `SELF_ASSESSMENT_UPDATED.docx` with evidence and no more than fifteen ML claims, and the
videos: **3-5 minute nontechnical demo** and **5-10 minute technical walkthrough**.
Prominently link the videos. The reflection has its own points; category caps still
apply. An Individual Contributions section is required for groups, not this solo
project. Audit final setup from a clean environment.

For cohesion, keep one goal: evidence-grounded Duke academic assistance. Explain
problem -> RAG design -> experiments -> evaluation -> usable assistant. Every
claimed component should support it. Before submission, make the main code path
clear and decide which optional experiment files are worth retaining; do not
present abandoned mechanisms as major deployed ML contributions.

December 6 cleanup completed: the current README and `docs/code_map.md` identify
the deployed path and intentionally retained comparison utilities. Old loose
trials/source snapshots are grouped under `results/archive/` with a hash/path map.
See `results/codebase_cleanup.md` for verification; this supports the clean-codebase
cohesion checkbox, without changing video-dependent claims.

## Next agreed priorities

1. Freeze the default on ordinary RAG and stop adding policy-engine mechanisms.
   Completed retrieval top-k tuning and retained k=3 provisionally; see `results/retrieval_tuning.md`.
2. Validate evaluation references and consolidate the existing experimental
   comparisons so the student can explain what failed and why.
3. Review and demonstrate the implemented terminal multi-turn history/context
   management and explicit follow-up checks; see `docs/conversation.md`.
4. Functional local web UI is implemented and staff acceptance of local hosting
   is confirmed by Abigail. Finish walkthrough, demo, repository publication
   and final review. Do not start an unrelated modality or training exercise
   simply to collect points.

### Model-understanding to-do (added December 4)

- [x] Add concise comments/docstrings explaining MiniLM embeddings, normalized
  vectors/cosine similarity, and the retrieval implementation choices.
- [x] Add concise comments/docstrings explaining Gemma's transformer attention,
  next-token generation, source conditioning, context limits and generation settings.
- [x] Create `docs/model_explanation.md` with a longer student-readable explanation
  connecting these mechanisms to the assistant's observed successes and failures.
- [ ] Review and explain these concepts in your own words in the technical
  walkthrough. The 3-point model-understanding rubric item requires the video
  explanation; code comments and documentation alone do not fulfill it.

The restoration/review step did not start multi-turn or UI work. Terminal
multi-turn conversation followed on December 4, and the Bluebook local web UI
followed on December 5. Local hosting has been accepted per Abigail's Ed
clarification; the model-understanding walkthrough, final video links and public
repository submission remain unfinished.
