# Bluebook web interface checks

December 5, 2026. The web app adapts the existing RAG chat; these checks establish
UI/transport integration, not overall factual answer accuracy or public deployment.

## Software checks

All **92 unittest cases pass**, including nine new web tests: separate session
contexts, reset/deletion, malformed/oversized requests, foreign-origin/host rejection,
busy-request handling and error recovery, busy-session deletion, expiry/capacity,
citation/evidence projection including PDF pages, and page/assets/response headers.
JavaScript also passes `node --check web/static/app.js`.

## Browser and visual checks

Installed Chrome was driven with an isolated Playwright helper after the native
browser-control tool failed to initialize. Screenshots were rendered and visually
inspected; mobile text spacing, headline wrapping and text sizes were refined.
Final fixture/UI checks were rerun after those cosmetic/focus refinements.

- Desktop welcome at 1440 x 960, composer disabled until text is entered.
- About dialog opens/closes; suggested question starts a chat.
- Numeric citation opens the right evidence. Three references to the same ARC
  page become one card while preserving all individual passages and labels.
- A simulated connection error displays useful feedback; retry recovers without
  duplicating the user's message. New conversation clears the transcript/session.
- Mobile layout at 390 x 844 has no horizontal overflow; navigation and About work.
- No unexpected browser JavaScript or content-security-policy errors were recorded.

`results/web/browser_checks.json` records these final six grouped checks.
Recorded-answer/error network interceptions were confined to the test browser;
they are not live inference results or production server features.

## Real backend integration

`results/web/browser_checks_live.json` additionally records:

1. A real browser question, `How do I sign up for free tutoring at Duke?`, reaching
   Flask, a real `ChatSession`, current retrieval and local Gemma. It returned
   `answered`, mentioned Penji, retained ARC sources and displayed a merged card.
2. A real `What is my GPA?` request returning `insufficient_evidence` and no sources
   through the existing private-record guard.

The live check preceded the last cosmetic text-spacing/focus refinements; the
Python inference adapter/backend did not change afterward. Fixture/UI checks
were repeated on the final assets. Source/citation entailment and completeness
limitations from earlier evaluations remain; seeing a source card is not proof
that every claim is supported.

## Artifacts and practical scope

- `results/web/desktop-welcome.png`, `mobile-welcome.png`: final welcome layouts.
- `results/web/desktop-sources-fixture.png`: recorded-answer presentation only.
- `results/web/desktop-loading.png`, `desktop-live-answer.png`: real request states.
- `docs/web_interface.md`: launch, architecture, state handling and test commands.

The local server binds to `127.0.0.1:8000`; no hosted deployment was performed.
The browser, Python server, corpus/index and local model must be available on the
same machine for this setup. Sessions are ephemeral and independent across page
loads/tabs. Mobile screenshots are Chrome viewport emulation, not physical-device
or cross-browser certification. No comprehensive security/accessibility audit is
claimed. No ML prompt, corpus, model weights or model-training behavior changed.
