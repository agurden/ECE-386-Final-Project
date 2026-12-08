# Source inventory

Selected November 27, 2026. Tracking parameters were removed from the supplied URLs.

Expanded December 4 with [19 campus-support pages](campus_resources.md), without
refreshing the earlier snapshots. Every source retains its own access date.
Added the official [ARC signup instructions](https://arc.duke.edu/peer-education/getting-started/)
on December 4 after a tutoring signup question exposed missing procedural evidence.
This page retains its action links and common eligibility guidelines. Its separate
Study Connect signup accordion is excluded from the tutoring evidence to avoid
mixing two services; full HTML is retained. `tutoring_signup_snapshot.json` records
hashes and the explicit section selector.

## Current corpus

The current build contains **8,600 source records and 17,480 chunks**. A source record can be a page/entity within a publication; this is not a count of distinct documents.

| Collection | Active records | Coverage and review status |
| --- | ---: | --- |
| Initial HTML sources | 3 | Academic Resources and two ECE course descriptions. |
| Full official 2026-27 undergraduate bulletin | 7,881 | All content pages 7-3546, split at course/program/policy boundaries with PDF page provenance. Includes degree requirements, majors, minors, certificates, and course descriptions. |
| Curated support/advising/planning pages | 18 | ARC, including detailed peer-tutoring/SAGE signup instructions; writing, math help, libraries, accommodations, Trinity/Pratt advising, ECE planning, and academic plan changes. |
| Campus-service expansion | 19 | Career advising, food/basic needs, emergency-funding process, OIT, student organizations, housing, transit/bicycling, library borrowing/spaces/research help and classroom reservations. Raw HTML, action links, audience labels and dates retained. |
| Verified ECE documents | 90 | Two cohort-specific handbooks and the current checksheet; editions checked against downloaded covers. |
| Additional program guides | 589 | Departmental requirements pages, checklists, and handbook page extracts. Most still require manual edition/cohort review. |

See [program-by-program coverage](program_coverage.md) and `program_coverage.json` for the 156 program codes detected from bulletin entries. Departmental guidance was found or linked for each detected code, but this is not an exhaustive handbook audit. Some programs use web requirements instead of publishing a handbook. A guide discovered via a program link is not automatically applicable to that program, degree variant, or every cohort.

Collection evidence: `catalog_snapshot.json`, `resource_snapshot.json`, `departmental_snapshot.json`, and `program_guide_discovery.json` record source URLs, hashes, dates, and discovery failures. The bounded discovery pass initially attempted 381 URLs, followed by researched corrections for stale/missing starting links. Duplicate, proposal-only, news, and superseded ECE source records were excluded from active retrieval while their downloads/discovery history were preserved.

Known discrepancy: the bulletin's Science and the Public certificate link is stale, while the current Science & Society website uses Science & Technology: Policy & Practice. Equivalence and applicable cohorts are not established; these names and requirements must not be silently merged.

The full-catalog extractor uses spatial reading order: PDF object order alone placed several course headings before their bodies. Synthetic tests and rendered sample pages verify boundary handling. Extraction over all pages does not prove every table, diagram, course association, or requirement was interpreted correctly. Diagram arrows and editable checksheet interactions are not represented by plain text.

All sources are dated snapshots. Hours and course lists can change. An official course description is not live registration availability, a complete list of eligible electives, or a private degree audit. Earlier entry-year bulletins are not comprehensively indexed. Retrieval filters explicitly incompatible cohort labels when an entry term is stated; unknown labels remain unverified. Explicit ECE handbook-selection questions additionally use verified cohort-cover metadata lookups. This routing has not been generalized to every department.

## Initial pilot sources (historical)

| Source | Initial use | Coverage limits |
| --- | --- | --- |
| [Policies & Procedures](https://undergraduate.bulletins.duke.edu/policies-procedures/outline) | Navigation reference | Detailed sections listed below are extracted from the linked official PDF snapshot. |
| [Academic Resources](https://students.duke.edu/get-assistance/resources/academic-support/) | Searchable source | General advising, ARC, Pratt, Trinity, and study-away resources. The page displays an August 20, 2025 update date. |
| [Course directory](https://undergraduate.bulletins.duke.edu/courses) | Discovery reference | Course descriptions now come from the full bulletin PDF; the live directory is not queried at answer time. |
| [ECE 110L](https://undergraduate.bulletins.duke.edu/courses/0171241) | Searchable source | Individual course description from the 2026-27 bulletin. |
| [ECE 230L](https://undergraduate.bulletins.duke.edu/courses/0174281) | Searchable source | Individual course description from the 2026-27 bulletin. |

Saved text is mechanically extracted source content, not an AI-written policy summary. Course listings do not establish live seat availability or a particular semester's schedule.

## Seven-section pilot (historical, superseded by full extraction)

The seven supplied landing pages rendered outlines on a plain HTML download. Their complete sections were initially extracted from the official PDF. That selected-section index has been replaced by full bulletin extraction; the original selection report remains in `docs/bulletin_snapshot.json` as historical provenance. The snapshot is cached at `data/raw/2026-27-undergraduate-bulletin.pdf`.

| Selected section | PDF pages containing selected text |
| --- | --- |
| A.4. University Policies | 10-12 |
| A.5. University Resources | 12-14 |
| B.5. Academic Guidance & Support | 28-30 |
| C.1. General Academic Policies | 34-41 |
| C.2. Courses & Registration | 42-45 |
| C.3. Grading & Grade Requirements | 45-46 |
| C.4. Credit for Courses Taken Elsewhere | 47-49 |

There are 26 new page-based documents and 29 source records total. Text is clipped at major section boundaries so a shared PDF page does not bring neighboring, unselected sections into the corpus. Section outlines, repeated headers, and footers are omitted. Cross-page continuation text and school-specific qualifications are retained. Representative rendered pages from all seven sections were visually inspected. PDF tables and passages spanning page/chunk boundaries still require careful evaluation.

Each bulletin record includes its original Duke landing-page URL, academic year, snapshot URL, and one-based PDF page number. The answer CLI displays an additional direct PDF-page link for cited bulletin evidence. This is a dated snapshot, not a live policy feed. It does not cover every Duke policy, full degree requirements, private records, or every course.
