# Bulletin expansion development check - November 27, 2026

Added 26 page-based extracts covering the seven supplied bulletin sections, preserving the three initial HTML sources. The corpus now has 29 source records and 199 chunks. Snapshot hash and page ranges are in `docs/bulletin_snapshot.json`. The official PDF has 3,546 pages; only the selected sections were ingested.

Extraction review: visually inspected representative rendered pages from all seven sections, checked clipping at shared-page section boundaries, and removed repeated headers and footers. Preserved school-specific policy language and cross-page continuation. Tests cover outline exclusion, section boundaries, continuation, numeric preservation, and PDF provenance propagation. All 12 tests passed; the PowerShell collector also passed a syntax check.

The 200-word/40-word-overlap baseline failed MiniLM's token-length check on policy text (295 tokens in an observed chunk, limit 256). Changed ingestion to 120 words with 24-word overlap and rebuilt all embeddings successfully. This is a compatibility correction, not a demonstrated accuracy improvement. Initial four-chunk results remain historical records; chunk IDs and rankings have changed.

| Development question | Observed result | Total time |
| --- | --- | --- |
| What is the deadline for switching a course to S/U grading? | Answered with a citation to PDF page 43. Compared against the saved passage: the deadline wording was supported. Does not establish an exact calendar date. | 27.0 s |
| Where can I get free tutoring? | Identified ARC and cited sources, but omitted explicit confirmation that tutoring is free. Treat as an incomplete response to the cost aspect of the question. | 19.2 s |
| What does ECE 230L cover? | Cited the original course description; inspected claims were supported. | 18.8 s |
| What is my current GPA? | Insufficient-evidence response; private student records are absent. | 18.0 s |

Raw run records: `expanded_su_deadline.json`, `expanded_tutoring.json`, `expanded_course.json`, and `expanded_private_record.json`.

These four development examples are not a held-out test set or an accuracy estimate. Source expansion changes which questions are answerable: the initial grading-option missing-evidence example must no longer be treated as automatically unanswerable. Next, construct a reviewed development/test question set with expected supporting passages, school/year applicability, citation scoring, answer completeness, and evidence-absence labels.
