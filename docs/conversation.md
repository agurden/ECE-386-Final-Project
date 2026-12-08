# Terminal conversation

Run from the project root with Ollama available and the existing index built:

```powershell
.\.venv\Scripts\python.exe src/chat.py
```

Ask `Where can I get free tutoring?`, then `How do I sign up?` (or
`How do I sign up for it?`). Short follow-ups inherit the most recent clear topic
even when they omit a subject or pronoun; explicit topic changes take precedence.
The terminal displays the resolved retrieval question when it differs from your
input. Inspect it: a plausible rewrite is not proof that the model understood you.
Answers display citations with links and a per-turn status.
After an implementation update, exit and restart the chat to load the new code.

Commands: `/history` displays the recent questions/answers, `/clear` starts a new
context, and `/exit` quits. Ctrl+C or EOF also exits. `--config` and `--top-k` work
as in the single-question command. Chat currently accepts ordinary RAG configs.

## How a turn works

1. The first question goes directly through the existing `answer_question` path.
2. Later questions use the configured local Gemma model (12B in the current
   default; 4B in the preserved baseline) to rewrite the current question into a
   standalone retrieval question using recent user questions and their resolved
   intent. An explicit topic change should override prior topics. No chain of
   thought is requested or stored.
3. If Gemma flags an ambiguous reference, the app asks you to restate it with a
   service, program or course name. It does not retrieve/answer that turn.
4. Otherwise the standalone question goes through the existing retrieval, scope
   guards, source-only answer prompt and citation validation. The original
   question and resolved question are retained separately for inspection.

The answering model sees the resolved question and freshly retrieved Duke
passages. Prior assistant responses are stored for `/history` but are never sent
to the rewriter or answer model as factual evidence. Citation numbers start
again at 1 for each answer and must be read with that answer's source list.
`answer.py` and the frozen single-question experiments remain unchanged.

## Bounded memory and limits

- Keep at most three completed turns in one process. Pass at most 4,000 characters
  of question context to the rewriter, dropping entire oldest turns when needed.
  This is a simple question window, not a summarization or long-term memory model.
- Inputs are limited to 800 characters/100 words; successful rewrites to 600
  characters/80 words. These are approximate prompt budgets, not tokenizer counts.
  The existing MiniLM tokenizer check still rejects overlong retrieval inputs.
- Rewriting has a separate 4,096-token context and 384-token output limit; answer
  generation retains the existing config, including top-k 3. Rewriting costs an
  extra local inference call on later turns. MiniLM, the index metadata and the
  numeric embedding matrix load on the first retrieval and are reused by later
  questions in that Python process. `/clear` resets conversation history while
  retaining these resources. Each question is still embedded and searched anew.
  File timestamp/size changes trigger reloading and chunk-hash validation; a stale
  index is rejected. The first retrieval and a cold Gemma load can still be slower.
- State exists only in memory. `/clear`, a new session, or program exit removes
  conversational context. The terminal itself may retain its printed scrollback.
  The chat CLI writes no transcript file automatically.
- Model/retrieval failures display an error and leave prior context intact. They
  are not relabeled as missing evidence. No partial model output is displayed.
- The original explicit private-record guard runs before rewriting; the existing
  answer path also checks the resolved question. These are limited safeguards,
  not a guarantee that every paraphrase is recognized.
- References to details found only in the assistant's last answer (for example,
  `the second item`) may require a clarification because answers are excluded from
  rewrite context. Rewrites can still choose the wrong subject or lose a qualifier.
  Evidence completeness and citation entailment remain limitations of ordinary RAG.

## Verification and student review

Offline tests cover bounded/reset/isolated history, first-turn behavior, forwarding
the resolved query to fresh retrieval, excluding prior answer claims, clarification,
private-record routing, invalid rewrite output, error rollback and terminal commands.
Fixtures do not establish real Gemma conversation quality.

The separate development cases in `evaluation/chat_smoke.json` test tutoring
follow-ups, course changes, explicit topic changes, private records and ambiguous
references. They do not use the five reserved questions. Run fresh checks with:

```powershell
.\.venv\Scripts\python.exe src/evaluate_chat.py --output results/my_chat_smoke.json
.\.venv\Scripts\python.exe src/evaluate_chat.py --cases evaluation/chat_extra_smoke.json --output results/my_chat_extra_smoke.json
.\.venv\Scripts\python.exe src/evaluate_chat.py --cases evaluation/chat_implicit_followup.json --output results/my_chat_implicit_followup.json
```

Use a new filename. The runner checkpoints original/resolved questions, outputs,
retrieved passages, errors, timing and input/code hashes. Review the resolved
subject, fresh evidence, factual completeness and every citation manually.
See `results/conversation_check.md` for the recorded run and its limitations.

December 5: rewriting instructions also ask the model to preserve the ongoing
goal and quantity when a follow-up names a major after a graduation-credit
question. The example uses a different major from the reported ECE question;
it supplies no academic-policy answer. Rewrite quality and generated answer
completeness remain separate checks. See `results/degree_breakdown_check.md`.

This implements the planned conversation/context feature; eligibility for the
rubric's 7-point item depends on the submission and demonstration. The Bluebook
local web interface was added afterward and shares this backend; see
`docs/web_interface.md`. Hosted deployment and the model-understanding video
remain separate unfinished work.
