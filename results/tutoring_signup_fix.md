# Tutoring signup evidence repair

December 4, 2026. Provisional OpenAI Codex inspection of saved passages and
answers; student verification remains necessary. These are development checks,
not held-out accuracy. Reserved project questions were not evaluated.

## Problem and causes

The student's two signup phrasings retrieved a certificate application form and
a BME handbook. Gemma listed ARC services rather than signup instructions; one
answer incorrectly assigned a registrar email/phone to ARC. Citation-ID checks
accepted those labels because they check existence, not source entailment.

`tutoring-retrieval-before.json` preserves six query score vectors, selected
passages and original code/data hashes. For the original signup question the
certificate-form chunk scored 0.640, above the BME handbook at 0.622. Similarity
is not authority or confidence. The saved ARC overview had no detailed Penji
procedure, and its older extraction omitted hyperlink destinations.

## Changes and unsuccessful intermediate checks

1. Collected the official ARC Getting Started page with signup URLs retained.
   `tutoring-retrieval-after.json` shows that adding the full page alone did not
   fix the answer: a Study Connect section ranked first and its Airtable form was
   incorrectly presented as the peer-tutoring route.
2. Combined BM25 keyword/title ranks and MiniLM ranks with reciprocal-rank fusion,
   retaining existing entity/cohort priorities. `tutoring-hybrid-answers.json`
   shows better topic relevance but continued mixing of tutoring and Study Connect.
   A broader-title prototype is also preserved; it did not remove that competing
   section reliably. These failed checks are not counted as QA successes.
3. Curated a clear source boundary: exclude the page's separate Study Connect
   signup accordion while retaining Peer Tutoring/SAGE signup and shared
   enrollment/attendance guidelines. The collector implements a general optional
   CSS exclusion, configured in the seed. Full HTML is retained for inspection.
   This is evidence selection, not a hardcoded tutoring answer.

BM25 uses fixed k1=1.2 and b=.75; fusion sums 1/(60+rank). These constants were
not tuned on a validation set. Original cosine, keyword and fusion scores are
recorded separately. The language model, answer prompt, inference settings and
top-k 3 were unchanged. No new embedding model or training was introduced.

## Final checks

`tutoring-signup-final.json` saves seven fresh generated answers with evidence and
code/config/data hashes. All seven returned `answered`, with no runtime errors;
that status is not a factual grade.

| Question | Reviewed observation |
|---|---|
| How do I sign up for free tutoring at Duke? | Now gives Penji with Duke email, states enrollment-in-course condition, and cites the ARC page. No certificate form/registrar contact or Study Connect form. Still omits some group-selection/waitlist details |
| How do I sign up for the free tutoring at Duke? | Same basic correct route and qualification; all three selected passages are from the ARC signup source. Detailed steps remain incomplete |
| Where can I get free tutoring? | Retrieves ARC overview/signup evidence, but generated answer is verbose and lists only part of the individual-referral conditions; not full success |
| How can I reset my NetID password? | IT sources and the same self-service answer as the earlier control |
| How do I book a writing consultation? | Retrieves the appointment page first, but the answer adds dissertation-specific detail and is not a clean undergraduate booking guide |
| What does ECE 230L cover? | Exact course remains first; description covers devices, lecture topics and lab work |
| How can I enroll in free peer tutoring? | Still answers mainly eligibility rather than the Penji process, and `Enrollment is with a Peer Educator` is not established by the cited passage. This paraphrase remains a failure |

The two reported signup phrasings improved in this development check; this is
not evidence that all signup paraphrases or other topics are fixed. There is no
overall accuracy estimate or isolated attribution of improvement to fusion alone:
the source corpus and section extraction also changed. Answer completeness,
eligibility qualification and relation/entailment errors remain material limits.

## Integrity and reproduction

Current corpus: 8,600 source records, 17,480 chunks. All 17,473 chunks outside the
new source were preserved. Final source regeneration reused the existing ingestion
and tokenizer-fitting functions on just that source; a full ingestion with the
saved seed/source recreates the same extraction. Index rebuild reused 17,475
vectors and embedded five distinct changed texts.

`docs/tutoring_signup_snapshot.json` records HTML/text hashes, date and excluded
selector. The complete-page intermediate snapshot is preserved separately in
`tutoring_signup_snapshot_before_sections.json`; earlier artifacts retain their
original hashes. `tutoring_dense_retrieve.py.txt` preserves the preceding retrieval
implementation. The earlier top-k sweep used that preceding ranking/corpus; k=3
is carried forward and is not newly shown optimal for the updated pipeline.

All 79 software tests passed, including added lexical/fallback and service-section
boundary regressions. Software checks and source-based answer inspection are
separate. No model-confidence claim follows from either similarity or valid
numeric citations. See `docs/retrieval.md` and `ATTRIBUTION.md` for implementation.
