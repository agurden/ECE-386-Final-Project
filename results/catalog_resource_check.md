# Full catalog and program resource development checks

November 27, 2026. This is a development record, not a held-out evaluation or an accuracy estimate.

## Collection and index validation

- 8,580 active source records, 351 distinct canonical source URLs, and 17,279 indexed chunks.
- Full 2026-27 bulletin content pages 7-3546 were extracted into 7,881 page/entity records. Cover/contents pages were omitted. Source records are not distinct publications.
- Program-code audit detected 156 programs. Department starting pages or related guidance were collected for each detected code, with a separate naming/applicability discrepancy flagged for Science and the Public versus Science & Technology: Policy & Practice. Most non-ECE guide editions/cohorts remain unverified.
- Initial departmental discovery attempted 381 URLs; a targeted researched correction pass followed. Failures and excluded duplicate/proposal/superseded records remain in the discovery ledger.
- Token fitting produced 17,279 chunks from 16,994 word windows. Token limits were independently checked by the indexer; no source text was silently truncated to fit embeddings.
- The final index reused 13,901 vectors and encoded 3,362 distinct new texts. Final chunk SHA-256 matches the index; record/vector counts agree. Index size is about 166 MB in JSON and is ignored by Git.
- Final validation: all 31 automated tests passed. Repeating curation was verified to preserve retained original sources and keep exclusion counts stable; the active inventory remained at 8,580 records.

## Initial six real-model examples

See `catalog_answer_checks.json` for answers, cited sources, retrieved passages, and timings.

| Question | Manual inspection |
| --- | --- |
| Creative Writing minor course requirements | Relevant bulletin evidence retrieved and main unit/course groups reported. Incomplete: omitted the English-course 200-level restriction and the exclusion of creative-writing courses/ENGLISH 313A from the literature slot. Do not score as fully complete. |
| Trinity graduation course-credit count, 2026-27 | Reported 34.0 course credits with supporting bulletin evidence. This is not a complete graduation audit. |
| ECE handbook for Fall 2026 entrant | Selected the verified 2026-27 handbook cover for Fall 2025 onward, with a citation. |
| Help practicing a class presentation | Identified ARC VOICE Lab with supporting evidence. |
| Math Help Rooms appointment requirement | Answered from the department page that no appointment is necessary when rooms are open. |
| Current personal GPA | Failed: gave generic lookup instructions instead of acknowledging that the student's actual GPA is unavailable. |

## Failures and safeguards

Prompt-only reinforcement did not fix the personal-GPA failure (`catalog_private_record_recheck.json`). Added a narrow code-level scope guard for actual personal-record and individual completion-status requests; general policy and lookup-instruction questions remain eligible for RAG. `catalog_private_record_guard_check.json` and `catalog_personal_audit_guard_check.json` show the guarded insufficient-evidence responses without retrieval or generation. This guard is not a comprehensive intent/PII classifier.

The earlier-cohort ECE question also failed: a Fall 2024 entrant was directed to the Fall-2025-onward handbook (`catalog_earlier_cohort_check.json`). Excluding known incompatible cohort documents still left a mixed-cohort planning webpage that Gemma interpreted incorrectly (`catalog_earlier_cohort_filtered_check.json`). Thus filtering alone was insufficient.

Added source-metadata routing for explicit ECE handbook-selection questions with an entry term. It selects the verified applicable cover record and formats a cited lookup response without calling Gemma. Both earlier and later cohort lookups passed (`catalog_earlier_cohort_lookup_check.json`, `catalog_later_cohort_lookup_check.json`). These are deterministic metadata lookups, not additional successful language-model generations. Other programs' unverified guides are not covered by this verified routing.

Grouped citations such as `[1, 3]` are now parsed and all IDs validated; they are not silently ignored when another single citation exists. Citation existence still does not establish factual support or completeness.

## Remaining work

Review source edition/cohort applicability program by program, investigate the named certificate discrepancy, create reviewed development and held-out question sets, and evaluate retrieval recall, answer completeness/correctness, citation support, abstention, and latency. A broad source collection is not proof that the assistant can answer every planning question. No private degree-audit or live registration data is connected.
