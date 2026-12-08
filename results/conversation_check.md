# Terminal conversation development checks

December 4, 2026. Provisional OpenAI Codex inspection of saved outputs/passages;
student review is still needed. These checks exercise integration, not independent
held-out accuracy. The five reserved project questions remain unused.

## Implemented behavior

`src/chat.py` keeps three recent in-memory turns and rewrites later questions
using recent user questions/resolved intent. It calls the existing ordinary RAG
answer path on the standalone question, with fresh evidence and per-answer
citations. Prior assistant text is excluded from rewrite/answer evidence.
`/history`, `/clear`, `/exit`, input limits, context limits and recoverable errors
are implemented. Original single-question generation/retrieval code is unchanged.

## First and revised checks

Both runs use the same five dialogues, ten turns, existing index and default
Gemma 3 4B configuration. The first run (`chat_smoke.json`) unnecessarily asked
for clarification on a tutoring reference and an indirect personal-GPA question.
It also rejected the ECE 110L output for invalid/missing citations. These failures
were preserved. The original chat code is `chat_smoke_v1_chat.py.txt`.

The rewrite prompt was revised to separate subject resolution from answerability
and include examples derived from these development cases. The revised run is
`chat_smoke_v2.json`. Several examples overlap the checked questions: this is
explicit development feedback, not an independent few-shot generalization result.
The original evaluation runner, used for both ten-turn runs, is preserved as
`chat_smoke_v1_evaluate_chat.py.txt`; the current runner additionally accepts
`--cases` for other dialogue files.

| Revised dialogue | Context behavior | Answer/evidence limits |
|---|---|---|
| Free tutoring -> signup | Rewrites to `How do I sign up for free tutoring at Duke?` | Answer only lists ARC services, omitting signup; incomplete despite correct subject resolution |
| ECE 110L -> ECE 230L | First answer rejected for missing/invalid citations; next turn therefore has no history | ECE 230L answer is returned, but this dialogue does not demonstrate successful contextual course switching |
| Writing help -> NetID reset | Explicit NetID question remains unchanged despite writing history | Reset answer has IT citations; initial writing answer incorrectly presents Writing 255 consultant training as a route to receiving help |
| GPA lookup -> actual value | Rewrites to `What is my actual GPA?`; existing private-record guard returns insufficient evidence | No personal GPA is invented; first lookup answer uses school-specific NSOE advice and is not a general Duke-wide procedure |
| Tutoring vs writing -> `it` | Returns clarification with no retrieved/generated answer for that turn | Appropriate because two services are plausible |

The revised run has seven `answered` statuses, one citation-validation error,
one private-record abstention and one clarification. `answered` only means the
existing format/citation-ID checks passed. It does not establish factual truth,
completeness or source entailment. The preserved incomplete answers illustrate
that distinction. The recorded course error is not counted as a success.

## Additional wording checks

`chat_extra_smoke.json` contains two additional dialogues (four turns), specified
in `evaluation/chat_extra_smoke.json` after the prompt revision. Their follow-up
wording is absent from the rewrite examples. These are still small development
integration checks, not a randomly selected or held-out benchmark.

| Dialogue | Context behavior | Answer/evidence review |
|---|---|---|
| ECE 230L description -> `Which prerequisites does that course have?` | First turn succeeds; follow-up resolves to `Which prerequisites does ECE 230L have?` | Answer falsely says ECE 331L is a prerequisite. Its cited handbook passage says ECE 331L has ECE 230L as a prerequisite: the relationship was reversed |
| Oral presentation support -> `How do I make an appointment for that?` | The first answer abstains; the next turn still correctly resolves the intended oral-presentation appointment question | Answer cites Career Center/Handshake appointment instructions, which do not establish a booking route for oral-presentation support; this is unsupported specificity |

These four turns have three `answered` statuses and one abstention, with no
runtime errors. Both follow-up subjects resolve correctly, while both resulting
answers have substantive evidence failures. No full-answer success rate is
inferred from query-resolution success.

## Verification and interpretation

### User-reported subjectless follow-up

The student then reproduced `Where can I get free tutoring?` -> `How do I sign up?`
returning unnecessary clarification. Initial checks had not covered this wording
without `for it`. Adding more instructions (`chat_implicit_followup.json`) and
then more examples (`chat_rewrite_regression_v2.json`, rewrite-only) still failed.
Those failed attempts and their code snapshots are preserved.

The prompt was simplified to continue the most recent named topic for a
subjectless follow-up and distinguish a single broad service from two explicit
competing subjects. In seven real local rewrite-only checks
(`chat_rewrite_regression_v3.json`):

- `How do I sign up?` resolves to signing up for free tutoring at Duke.
- `How can I enroll?`, `Where do I go?`, and `How do I sign up for it?` also resolve
  to tutoring. The last paraphrase drops the earlier cost qualifier "free";
  qualifier preservation still needs inspection.
- A tutoring/writing comparison followed by signup still asks for clarification.
- An explicit NetID question takes precedence over tutoring history.
- The indirect actual-GPA request remains a request for private GPA information.

These checks call the real rewriter without retrieval/answer generation. They
show development-case intent behavior, not factual QA performance or guaranteed
generalization. The prompt contains related examples and was revised using this
feedback. Restart the terminal chat after code changes: its imported prompt does
not update in an already running Python process.

Full-pipeline verification (`chat_implicit_followup_fixed.json`) then completed
both dialogues, four turns, without runtime errors. The exact reported follow-up
resolves to `How do I sign up for free tutoring at Duke?`; the two-service control
still requests clarification. Recorded code/data hashes match the current inputs.
The tutoring answer again only lists ARC services rather than signup steps, so
the intent-resolution regression is fixed while answer completeness remains poor.
All 76 software tests passed after the final prompt revision.

All 76 software tests pass, including ten conversation tests. The actual terminal
entry point also completed a scripted history/private-GPA/clear/exit check.
These are separate from the real-model results above. The application stores
history in process memory only; the development runner explicitly saves outputs.
Saved code/config/data hashes were verified, using the preserved version-one code
snapshots for earlier runs. The unchanged `answer.py` also matches the preceding
retrieval-tuning experiment's hash.

The added conversation layer supports follow-ups without changing model weights.
It can still resolve intent incorrectly, and the downstream RAG system can omit
qualifications or answer from incomplete evidence. References to an assistant-only
list may require clarification because assistant text is excluded from context.
No overall accuracy improvement, deployment, web UI, or automatic rubric score is
claimed. See `docs/conversation.md` for commands and context budgets.
