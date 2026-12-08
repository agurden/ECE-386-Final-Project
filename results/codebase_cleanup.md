# Final codebase cleanup — December 6, 2026

The selected app remains ordinary RAG with MiniLM retrieval and Gemma 3 12B.
No source refresh, reindexing, model/prompt tuning or reserved-evaluation rerun
was performed during cleanup.

## Organization and documentation

- Replaced the sprawling README with current setup, video placeholders, final
  metrics, limitations and the active pipeline. The original is archived.
- Corrected the stale model README, which still named 4B as the deployed default.
- Added `docs/code_map.md`, `results/README.md` and `videos/README.md` so the app,
  historical comparisons, final evidence and recording tasks are easy to find.
- Grouped 25 loose trial outputs/source snapshots under `results/archive/`.
  `path_map.json` records old/new paths and SHA-256; file contents and frozen
  evaluation JSON/manifests are unchanged. Current Markdown links were repaired.
- Removed five redundant `.gitkeep` files in populated folders. Kept required
  empty-folder markers, local environments, saved source data, model caches and
  internal document-render QA. `tmp/` is ignored and is not application source.
- Retained historical comparison utilities at their original source paths,
  explicitly labeled in the code map. They preserve reproducibility and tests;
  the default does not enable their structured rendering path.

The only executable application change replaces a hardcoded 4B model name in
the Ollama connection-failure message with the selected configuration's model.
A failure-path regression test verifies the 12B message. Successful inference,
retrieval, source preparation and generated prompt construction are unchanged.

## Verification

All **110 tests passed** (1.643 seconds), and `pip check` reported no broken
requirements. All Python source/test files compile. An AST comparison against
the earlier source snapshot confirms that `answer.py` has no executable change
beyond the connection-error message. Hashes verify the saved source manifest,
chunks, index, all model JSON configurations, other active modules and complete
final reserved-run artifacts. This verifies preservation, not a fresh-machine
installation or an independent answer-quality review.

The local app was restarted on the current backend revision, with a real
tutoring/signup conversation and a separate private-GPA guard check recorded
in `cleanup_web_smoke.json`. These are readiness checks, not new accuracy results.
The machine-readable preservation record is `codebase_cleanup_verification.json`.

The self-assessment's clean-codebase checkbox is now supported: cohesion has
16 raw points, capped at 15/15. Video-dependent boxes and the fifteenth ML claim
remain pending. Videos, their links, the public source-repository link, student
review and actual submission remain delivery tasks.

AI-assisted cleanup and checks are documented in `ATTRIBUTION.md`.
