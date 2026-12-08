# General graduation and major questions: December 5 development check

Historical 4B check. A later combined context/layout/12B profile improves the
selected ECE dialogue; see `ece_overview_check.md`. The failures below are
preserved and are not scores for that later configuration.

Source selection improved; complete degree-breakdown generation remains unresolved.
The student clarified that these are general questions, not a personal degree audit.

## What the reported answer should cover

The official ECE [degree-planning overview](https://ece.duke.edu/students/bse-degree-planning/)
states 34 distinct courses. Its categories can be grouped as 16 general courses,
14 additional ECE-major courses and four free electives. The 14 include one
statistics/mathematics course, COMPSCI 201, five ECE foundations, four area
electives, one ECE 300+ elective, one extension elective and one design elective.
Placement, elective restrictions and entry-year rules need their qualifications.
This is a general overview, not a determination of an individual student's audit.

The saved bulletin's ECE program list describes a 14-unit major component alongside
the overall 34-unit degree minimum. Treating that component as the whole degree is
incorrect. The first reported answer's number 34 was supported for both Trinity
and Pratt; the answer still needed school/unit scope. The problem was not simply
an incorrect number.

## Retained changes

- Derive short program names from official Program Codes; respect degree and
  major/minor/certificate variants.
- Retrieve matching degree-planning overviews alongside catalog major sections;
  prefer a real `Degree Requirements` section over a marketing introduction.
- Bound expanded sections while omitting unrelated mission, sample-plan and
  archive material. Keep original chunk/page provenance and omission flags.
- For recognized broad graduation-credit questions, retrieve complete school
  policies instead of incidental totals in special-program/transfer rules.
- For general major questions with an available general overview, omit specific
  cohort checksheets and unrelated fillers. Explicit term questions retain
  cohort handling. Unknown source applicability is still unresolved.
- Ask conversational rewriting to retain the graduation-credit goal.

No policy answer/count is embedded in application code. Ordinary RAG, the original
answer prompt, MiniLM corpus/vectors and Gemma 3 4B default are retained. No index
rebuild, training or fine-tuning was needed.

## Actual final outputs

`degree-breakdown-v4.json` records seven real turns, the resolved questions,
evidence, timings and code/config/data hashes. This is post-hoc AI development
review; student reference checking remains pending. These are not held-out scores.

| Check | Source selection and generated behavior | Assessment |
|---|---|---|
| General graduation total | Full Trinity credit policy and full Pratt general requirements; answers 34 course credits. | Number/unit supported; still omits school names and cites only Trinity. |
| Reported ECE follow-up | Resolves to an ECE credit breakdown; retrieves the full ECE planning requirement section plus catalog major list. | Still fails completeness: omits general requirements, free electives and design; describes the major component in the context of the whole degree. |
| Standalone ECE | Same complete relevant source pair. | Same major-only/whole-degree confusion and omitted categories. |
| Mechanical engineering | Planning page supplies 34 = 19 general + 15 departmental. | States that split correctly, then gives a different 18-unit bulletin list without explaining the different grouping; misleading overall breakdown. |
| Tutoring signup | ARC signup evidence; gives Penji/Duke email and enrolled-course condition. | Basic route supported; not a claim of complete booking instructions. |
| ECE 230L | Exact course evidence; semiconductor/device/circuit topics and lab. | Supported by retrieved course description. |
| Personal GPA | Existing private-record guard, no inference/retrieval. | Correct abstention; not credited to Gemma quality. |

All seven turns completed without runtime errors. Software verification: **99
tests passed**, including seven added retrieval regressions. Tests check source
selection/bounds, not semantic correctness of generated answers.

Restarted the local web server with these changes. The welcome page, model
readiness and an actual guarded private-GPA request passed; that web request
does not call Gemma. `degree-breakdown-verification.json` also confirms all v4
code/config/data hashes and the restored answer implementation. Start a new
browser conversation after refreshing because the restart clears in-memory sessions.

## Failed trials and comparison limits

Original rankings/code are preserved in `degree-breakdown-before*`; the first two
real-model trials are `degree-breakdown-after.json` and `degree-breakdown-v2.json`.
The intermediate `degree-breakdown-final.json` is a **failed policy-expansion
trial**, despite its historical filename. A footer containing “Degree Requirements”
incorrectly triggered a section boundary and dropped school-policy content.
`degree-breakdown-policy-trial-retrieve.py.txt` preserves that code. The final
implementation excludes overview policies from that trimming; a regression includes
the misleading footer, and v4 retrieves the full 372-/604-word policies.

Additional frozen-evidence diagnostics retain failures rather than silently
replacing outputs:

- `degree-breakdown-diagnosis.json`: fewer passages and the already-installed
  Gemma 3 12B; neither reliably solved the full multi-source breakdown.
- `degree-layout-diagnosis.json`, `degree-overview-diagnosis.json`: restored
  snapshot whitespace, altered source ordering/quantity and overview instructions;
  omissions, false abstentions and citation-check failures remained.
- `degree-html-diagnosis.json`: HTML list formatting with a shorter prompt and
  a single ECE overview. 4B remained inconsistent. 12B covered the main categories
  in two inspected ECE outputs, with model-reported total times of roughly 63s
  and 61s; this combined format/prompt/evidence change is not an isolated model
  comparison or evidence of general accuracy. Not promoted to the default.
- `degree-review-diagnosis.json`: a 4B revision pass retained/invented errors;
  no self-review pipeline was deployed.
- `degree-compact-diagnosis.json`, `degree-primary-overview-diagnosis.json`:
  shorter instructions and/or just the planning overview still lost categories
  or failed format/answerability checks. Not promoted.

The primary remaining limitation is generation fidelity after relevant evidence
is retrieved. More data and a passing citation-ID validator do not establish a
complete, correct answer. Do not present these changes as a solved degree-audit
assistant or report a new overall accuracy score. Any next model/context change
needs broader reviewed development checks, not just the reported ECE wording.
