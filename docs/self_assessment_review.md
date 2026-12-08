# Self-assessment review before submission

Abigail Gurden, NetID asg66. The official Canvas template was found at
`C:/Users/agurd/Downloads/self_assessment_template.docx`; the filled copy is
`SELF_ASSESSMENT_WITH_LINES.docx`. This is the current copy, with verified
file/line evidence pointers for all fourteen existing ML claims. Earlier
`SELF_ASSESSMENT_DRAFT.docx` and `SELF_ASSESSMENT_UPDATED.docx` copies are retained;
use the copy with line numbers going forward. Locator/source hashes are in
`results/self_assessment_evidence_locators.json`.
Submit the editable DOCX separately on Gradescope,
as the template requests; the internal render PDF is not a submission deliverable.

## What is supported today

Fourteen proposed ML claims occupy fourteen of the fifteen available rows.
Their nominal values sum to 82 before the 73-point ML cap. This is a request
for rubric consideration, not an awarded or predicted grade. Staff determine
whether the evidence and non-overlap rule support each claim.

The source-collection, data-quality, retrieval, model-inference, conversation,
local UI, comparison and evaluation work have explicit evidence pointers in the
form. AI assistance is disclosed. Local hosting is treated as acceptable based
on Abigail's report of the staff clarification on Ed on December 6. Her notice
of submission after December 4 is also handled; neither needs to be requested again.

On December 7, Abigail reported reviewing the evaluation and approved the
AI-assisted reflection wording. No score changes were requested. The final
evaluation retains OpenAI Codex as the original scorer; the numerical scores
are not independently student-scored. The approved reflection text is already
in the DOCX. See `results/student_review_20261207.json` for the review record.

## Video-dependent work — updated December 7

- Demo link supplied and added to README/videos: https://youtu.be/Oge5pm5cuSk.
  MP4 duration is verified at 3:25, meeting the 3–5 minute requirement. Check that it uses no code, shows purpose,
  citations, follow-up behavior and a meaningful refusal. Abigail confirmed other
  people could play the link. The coding assistant did not inspect duration/content.
- Technical walkthrough uploaded and linked in README/videos:
  https://youtu.be/Jk_ov_qi9Uc. MP4 duration is verified at 9:37, meeting 5–10
  minutes. The model-explanation timestamp is requested for the final claim.
- Add direct links to README's Video Links section and the required videos
  directory; complete the repository-link field after publication.
- Only after recording, fill the reserved fifteenth ML row with the 3-point
  architecture/mechanism item and an actual video timestamp. This raises the
  nominal ML menu from 82 to 85; the cap remains 73.
- Both video-delivery boxes and the README video-links box are now checked,
  based on the recordings, guided content, supplied links and verified durations.
  Abigail explicitly directed that the self-assessment submission item be checked
  for her intended submission. This does not record an actual Gradescope upload.
  Final codebase cleanup is complete; see `results/codebase_cleanup.md`.

## Points and template discrepancy

The draft uses checked items only for its direction/cohesion subtotals. The
clean-codebase item is now checked: cohesion has 16 raw points, capped at
15/15. Following directions is now 16 raw points, capped at **15/15**, including
the self-assessment item at Abigail's explicit direction for the copy she intends
to submit. The category totals claim 103/103 overall; these are requested points,
not awarded grades. Repository publication/link entry and the actual Gradescope
upload remain delivery actions. The template's reflection row says **2 points**, while its
heading and the handout say **3 points**. The official template was preserved;
the draft conservatively uses 2 for that row. This discrepancy does not change
the 15-point category cap.

No training, fine-tuning, GPU-training, hosted-model API, distinct-architecture
comparison, framework RAG or separate sentence-embedding claim was added.
The 4B/12B comparison is within one family. Preprocessing refers to input-quality
controls; the custom-RAG claim refers to chunking and hybrid/reranking logic.
The latency claim uses measured durations, while the metrics claim uses
retrieval/answer/citation criteria. These distinctions help avoid counting the
same work under multiple ML items.

## Read before recording

Start with `docs/model_explanation.md`, then `results/final_evaluation.md` and
the five rows in the final run's `ai_reviewed_scores.csv`. Be able to explain
what each metric counts, which examples failed, why the demo is not an accuracy
estimate, and why model-size effects cannot be isolated from the combined
context/prompt changes. Use the saved source passages to check any disputed score.
