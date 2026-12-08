# Bluebook web interface

Bluebook is the local browser interface for the Duke assistant. It uses the same
`ChatSession`, retrieval resource cache, source-only answer prompt and local Gemma
configuration as the terminal chat. UI changes do not establish better QA accuracy.

## Open and run

Open Ollama first. With the project environment installed, run from the root:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/web.py
```

Open [Bluebook](http://127.0.0.1:8000). If the page already opens, a server is
already running and a second copy is unnecessary. Use `--port 8001` for another
local port or `--config models/gemma3-12b.json` for an already-installed alternate
ordinary-RAG model. Stop a foreground server with Ctrl+C. Startup rejects an
already-listening port to avoid multiple Windows workers serving different code
versions. The preflight is not a cross-process lock. `/api/health` includes a
startup backend revision for checking which code is actually serving requests.
Restart after Python
or template changes. No index rebuild is needed for the interface itself.

The UI starts quickly; the first real question still loads retrieval resources
and possibly Gemma. Later questions reuse MiniLM/index resources. Loading feedback
stays visible until a complete validated answer or an error arrives. Answers are
not streamed partially, and there is no fake-answer/demo mode in the server.

## What is implemented

- Responsive Duke-blue/warm-paper design, local serif/system typography and
  original SVG icon/campus artwork. No remote fonts or UI build tool is needed.
- Suggested questions, Enter to send, Shift+Enter for a newline, copy answer,
  loading feedback, useful model-connection/error states and retry.
- Multi-turn follow-ups with the resolved interpretation displayed when it changes.
- Clickable numeric citations. Cards combine duplicate references to the same
  source while retaining every original citation label and full cited passage.
  Expand a card for dates, cohort/scope notes, exact excerpts and PDF page links.
  An unverified applicability label is retained when present in source metadata.
- New conversation clears the old server session and visible transcript. About
  & sources explains scope, evidence limits and the independent student project.
- Mobile navigation, keyboard focus states, semantic controls, reduced-motion
  styling and a compact layout checked at 390px. No full accessibility audit is claimed.

## How the pieces connect

| File | Responsibility |
|---|---|
| `src/web.py` | Flask page/API server, in-memory session isolation, bounded session lifetime and serialized model requests |
| `web/templates/index.html` | Page structure, welcome cards, composer and About dialog |
| `web/static/app.css` | Colors, typography, layout, interaction states and responsive rules |
| `web/static/app.js` | Browser events, API requests, safe text/citation rendering, source cards and reset/retry |
| `web/static/icons.svg`, `favicon.svg` | Original vector assets |
| `src/chat.py` | Existing three-turn intent context and standalone-question rewriting |
| `src/answer.py`, `src/retrieve.py` | Existing inference, citations, safeguards and cached hybrid retrieval |

Browser -> `POST /api/chat` -> that tab's `ChatSession.ask` -> fresh retrieval ->
Gemma -> existing citation/format checks -> browser answer and source cards.
The app adds no factual-answer templates or new inference rules.

Each page obtains a random session token. Different tabs/page loads have distinct
contexts; no token/history is stored in cookies or local storage. The browser
shows the full current transcript, while only the three most recent backend turns
are used for follow-ups. Idle server sessions expire after an hour; at most 32 are
retained. No transcript database is created. Browser tab/terminal memory and
local server logs are separate from a saved chat-history feature.

Requests are serialized so two tabs cannot race on conversation/model initialization.
A second simultaneous question gets a retry message instead of mixed state.
Raw retrieved/model text uses text nodes rather than HTML injection. Source links
are HTTPS-checked before rendering. The API enforces question/request sizes and
same-origin browser writes; the server binds only to loopback.

## Checks and limits

All 92 software tests pass, including nine web transport/session tests.
`tests/browser_web_check.py` also exercises desktop/mobile behavior in installed
Chrome. Its saved-answer/error fixtures are explicitly network interceptions for
UI testing, not newly generated model answers. The `--live` check additionally
completed a real browser -> Flask -> Gemma cited tutoring answer and a real
private-record abstention. See `results/web_interface_check.md` and `results/web/`.

The existing RAG limitations still apply: a valid citation number is not entailment,
older/unverified guides may appear, and answers can omit steps or qualifications.
The UI exposes evidence and dates rather than asserting verified correctness.

This is a functional local web app, not a public hosted deployment. A grader can
run it with the documented environment, corpus/index and local model. Hosting on
another computer requires a suitable inference/data setup; a hosted static page
cannot call the student's laptop's loopback Ollama endpoint. A production WSGI
service and public hosting have not been implemented. On December 6 Abigail
confirmed that staff accepted local hosting on Ed. The local working app is
therefore the intended course deployment; additional public app hosting is not
an outstanding requirement. The required public source repository is separate.

## Optional browser-check reproduction

The helper is isolated under ignored `tmp/` and is not an application dependency:

```powershell
.\.venv\Scripts\python.exe -m pip install --target tmp/web-qa playwright
.\.venv\Scripts\python.exe tests/browser_web_check.py
.\.venv\Scripts\python.exe tests/browser_web_check.py --live
```

Use installed Google Chrome. The live check needs Ollama, the existing model and
the running app. Browser checks use separate temporary browser profiles.
