# ECE requirement overview: selected profile check

Implementation and live checks: December 5, 2026. Documentation finalized December 6.

The selected configuration now covers the requested ECE requirement categories
in the reported two-turn conversation and inspected standalone examples. This is
a targeted development result; it is not a new overall accuracy score or a
guarantee of complete advising across programs.

## What changed

The browser had been reaching an older Bluebook worker while several project
server launches were running. All verified project web launches were stopped,
then one current worker was started. Startup now detects an occupied local port;
the health endpoint reports a startup backend revision and configured model.
This is a preflight check, not an atomic process lock.

The selected ordinary-RAG profile also combines:

1. A complete degree-planning overview for a broad, unspecified-cohort request,
   when available, instead of merging it with a major-only catalog component.
2. Original HTML list hierarchy, used only after an exact normalized-word
   comparison with the indexed passage. Rendered words are checked again.
3. The already-installed Gemma 3 12B and a source-faithful overview prompt.

The main configuration is `models/gemma3.json`, identical to the saved candidate
`models/gemma3-overview.json`. The preceding 4B default is preserved as
`models/gemma3-4b.json`. The MiniLM index and source-text corpus did not change.
No academic answers, course names or credit counts are encoded in the new context
code; all answers still come from the pretrained language model over retrieved
evidence. No training, fine-tuning or source-rule renderer was added.

See `docs/context_layout.md` and `ATTRIBUTION.md` for implementation and provenance.

## Source-based expectation

The official ECE [degree-planning overview](https://ece.duke.edu/students/bse-degree-planning/)
supports a 34-course BSE overview with the following categories:

| Group | Components that should appear |
|---|---|
| General/supporting requirements | Writing, EGR 101L, computing, five math courses, three natural sciences, five liberal arts courses |
| Major core/support | An additional approved statistics/math course, COMPSCI 201, five ECE foundations: 110L, 230L, 250D, 270DL, 280L |
| Technical/design electives | Four area electives with the two-area/same-area condition, one ECE 300+ elective, one extension elective, one design elective |
| Free electives | Four free electives |

The tested dialogue includes these categories, preserves the distinction between
COMPSCI 201 and the five ECE foundations, and states source-based entry-year
differences. Math/science support courses are degree components; this review does
not establish course-enrollment prerequisites or eligibility to declare a major.
Detailed elective alternatives and all their exclusions still need source checking.

## Real end-to-end checks

`ece-overview-conversations.json` records seven turns with full evidence,
original/resolved questions, model/configuration, timings and code/data hashes.
These are post-hoc AI-reviewed development cases. Student review remains pending;
the reserved question set was not used.

| Check | Observed result | Conversation time |
|---|---|---:|
| General graduation total | Gives the supported 34-credit total with Trinity and engineering scope and citations | 52.0s, including first retrieval setup |
| Follow-up: ECE breakdown | Resolves the graduation-credit goal and includes all requested categories, including statistics/math, design, liberal arts and free electives | 73.4s |
| Explicit core/electives/liberal-arts question | Includes the categories in a prose overview; not a personalized degree plan | 30.8s |
| Tutoring signup | Supported Penji/Duke-email route and enrolled-course condition; not complete booking instructions | 18.0s |
| Follow-up: eligibility | Preserves tutoring context and gives the enrolled-course condition | 13.9s |
| ECE 230L description | Supported lecture topics; omits the laboratory component, so coverage remains partial | 12.2s |
| Personal GPA | Correct insufficient-evidence response from the existing private-record guard; not a Gemma-quality success | 0.0s |

Two additional actual HTTP chat turns are saved in `ece-overview-web.json`.
The active server identified its expected backend revision and 12B model. The ECE
answer covers the requested categories using the restored source list. A subsequent
mechanical-engineering question gives the source's high-level 34 = 19 general + 15
departmental split, without appending the incompatible 18-unit partial list seen
in earlier trials. That is a coarse overview, not a detailed ME course plan.

All seven conversational turns and both web turns completed without runtime errors.
All **106 software tests passed**. Software tests check integrity and application
behavior, not factual accuracy of every generated claim. Final build/configuration
and saved-artifact checks are recorded in `ece-overview-verification.json`.

## Failed comparisons and practical limits

The simpler 4B formatting prompt, HTML outline-only variants and response-section
schema did not reliably preserve courses/counts. The 12B model with the previous
mixed context also omitted categories or introduced incorrect restrictions.
Those attempts remain in `ece-overview-style-trial.json`, `ece-list-outline-trial.json`,
`requirement-sections-pilot.json`, `ece-overview-12b-trial.json` and
`ece-primary-12b-trial.json`. They were not deployed as successful solutions.

The positive frozen-evidence layout trial is `ece-verified-layout-trial.json`.
The selected profile changes model, prompt and context together. It does not
isolate a model-size effect or overturn the earlier November comparison's 6/15
strict full-answer result. Broader evaluation, prerequisite logic and exhaustive
qualification preservation remain unfinished. The larger model is slower, and
the listed timings are observed local runs rather than a latency guarantee.

For a fresh demonstration, open one Bluebook server, refresh the page and start
a new conversation. Ask the graduation-total question followed by the ECE
breakdown. Tutoring signup followed by eligibility is another inspected flow.
The application generates answers live; it does not match those questions to
stored answers or replay saved model responses.
