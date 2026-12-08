# Deterministic rule rendering: pilot review

Historical experiment: ordinary RAG has since been restored as the default at
the student's request. Rendering remains available only through an explicit
configuration; its scores are not part of the main model-performance claim.

Implemented November 28, 2026. OpenAI Codex reviewed the seven existing development
cases against the same source-derived checks. Student verification remains pending.
This evaluates a narrow hybrid-system component, not Gemma accuracy or held-out
performance across Duke programs.

## Result

| Output path | Fully correct, complete and source-supported on pilot checks |
|---|---:|
| Historical ordinary RAG | 4/7 |
| Historical structured evidence + Gemma | 4/7 |
| Direct rendering of structured source records | 7/7 |

All seven new records were produced through the normal `answer_question` function
with the default config. All have `answer_mode: structured_source_rendering`,
`model: null`, and zero generation time. **No model inference occurred.** Historical
arms were copied and labeled, not rerun. No question was added to the pilot or
taken from the five reserved questions.

The two partial-guidance cases count as successful because their reference checks
require correctly scoped partial answers, not invented complete prerequisites.
The CS answer follows the requested bulletin and discloses the departmental list
difference; it does not resolve entering-year applicability or a personal audit.

## What is now preserved

- CS prerequisite equivalents; required courses; the paired math alternative;
  one systems option; one AI option; all four elective units with QC,
  independent-study and DUS conditions; separate major/degree totals.
- The detected CS departmental/bulletin AI-list difference, with both citations,
  rather than merging different lists.
- Correct ECE target/prerequisite direction and original prerequisite/corequisite
  labels and alternative expressions.
- Mandatory minor-only scope and partial-evidence warnings for ECE230L/ECE280L.
  Catalog field absence is never stated as proof of no prerequisites.

These guarantees apply to the supplied typed records. The parser and semantic
curation can still be wrong; the source snapshots can be out of date. The pilot
is deliberately narrow, selected around known failures and inspected repeatedly.
Seven successes do not establish general academic-advising accuracy. The earlier
Gemma scores remain unchanged.

## Validation and artifacts

All **57 automated software tests pass**, including preservation of qualifications,
source-difference citations, refusal to combine academic years, and routing tests
showing pilot rendering skips generation while support questions still use RAG.
Default CLI smoke checks produced the scoped ECE card and full CS checklist.

Full answers, copied comparison arms, configuration/code/artifact hashes and
AI-reviewed scores are under `results/evaluation/structured-rendering/`.
`results/rendered_ece230l.json` and `results/rendered_csbs.json` are CLI examples.
No original downloads, embedding chunks/index or previous results were replaced.
The structured artifact was rebuilt to add typed output fields, a source-derived
minor prerequisite and the detected source difference. The default enables
rendering only within the existing bounded pilot; old configurations remain
available for generation comparisons.
