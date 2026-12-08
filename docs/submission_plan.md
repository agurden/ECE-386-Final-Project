# Submission plan

Abigail's plan: finish explanation/evaluation/self-assessment on December 6;
record the videos on December 7. Runtime features are frozen.

## Completed preparation

- Model mechanisms guide: `docs/model_explanation.md` and explanatory code comments.
- Input-quality evidence: `docs/preprocessing_impact.md` and its measured before/after artifacts.
- One-shot reserved evaluation and explicit metric definitions: `results/final_evaluation.md`.
- Edge-case analysis separating model behavior from application guards: `docs/edge_cases.md`.
- Official-template self-assessment: `SELF_ASSESSMENT_WITH_LINES.docx`, with
  verified line ranges for all fourteen current claims, rendered and checked.
- Reflection grounded in Abigail's comments and approved by her December 7:
  `docs/student_reflection.md`.
- Abigail reported reviewing the evaluation December 7; original AI scoring
  and frozen evidence are preserved. See `results/student_review_20261207.json`.
- Final codebase cleanup, dependency/test checks and evidence-preservation audit:
  `results/codebase_cleanup.md`. The self-assessment's clean-codebase item is checked.
- Local hosting accepted by staff on Ed, according to Abigail; no additional
  public app deployment is needed for this plan.
- Late-submission notice already posted by Abigail; do not ask her to post it again.

## Before recording

- Read the model guide and explain the attention/pooling/cosine/generation steps
  without simply reading the text. Trace the relevant functions in the code.
- Evaluation review reported complete and reflection wording approved by Abigail
  December 7. No score changes were requested. The document does not claim she
  personally wrote all AI-generated code or independently rescored every case.

## December 7 and final submission

- Demo recorded and link supplied December 7: https://youtu.be/Oge5pm5cuSk.
  Added to README and the videos directory. Abigail confirmed other people could
  play it. Check the 3–5 minute duration/content; the coding assistant did not inspect playback.
- Technical walkthrough uploaded: https://youtu.be/Jk_ov_qi9Uc. Added to README
  and the videos directory. Its file duration is 9:37, within 5–10 minutes. Add the technical
  model-mechanism timestamp as the fifteenth ML claim only after recording it.
- Both final MP4 files are present in `videos/`, alongside the direct viewing
  links. Verified durations: demo 3:25 and walkthrough 9:37. Both are below
  GitHub's 100 MiB file limit and can be committed without Git LFS.
- Publish the required public GitHub/GitLab source repository after final cleanup
  and a setup check. Model weights and `.venv` are not application source files;
  retain documented downloads/rebuild instructions.
- Self-assessment DOCX files are ignored by Git and retained locally for the
  separate Gradescope upload; no older form copies need to go in the repository.
- Fill the repository-link field and complete only the now-supported checkboxes
  and capped totals in the DOCX. Remove Draft from its title after final review.
- Submit the repository link and editable self-assessment DOCX on Gradescope.
  The template explicitly asks for DOCX, not a PDF conversion.
