# Results index

## Final evidence

- [Final submission audit](final_submission_audit.json): Git-eligible bundle, source-only tests and identical chunk rebuild.
- [Final reserved evaluation](final_evaluation.md): definitions, denominators, timing and failures.
- [Raw final run and review](evaluation/final-reserved-20261206/): original answers, frozen evidence and AI review.
- [Pre-run manifest](final_evaluation_manifest.json): original input hashes; preserved unchanged.
- [ECE/tutoring development conversations](ece_overview_check.md): targeted examples, not held-out accuracy.
- [Preprocessing impact](../docs/preprocessing_impact.md) and [raw measurements](preprocessing_impact/summary.json).
- [Final cleanup](codebase_cleanup.md): software checks and preservation bridge.
- [Attribution audit](attribution_audit.json): file-header coverage and unchanged code/configuration hashes.

## Controlled development experiments

- [Retrieval top-k comparison](retrieval_tuning.md).
- [Three answer-prompt designs](answer_instruction_comparison.md).
- [4B/12B generator comparison with fixed baseline evidence](generator_comparison.md).
- [Earlier retrieval/context changes](retrieval_improvement.md).
- [Degree-breakdown investigation](degree_breakdown_check.md) and [tutoring signup repair](tutoring_signup_fix.md).
- [Conversation checks](conversation_check.md) and [web interface checks](web_interface_check.md).
- [Optional structured generation](structured_pilot.md) and [deterministic rendering](rule_rendering.md).

Other root reports/raw JSON record earlier development stages. Their historical
defaults, timestamps and corpus sizes are not statements about the final app.
The `evaluation/` run directories preserve raw comparisons and metadata.
`documentation_code_baseline/` and `documentation_behavior_check.json` verify the
earlier explanation-only edits; later cleanup has its own verification record.

## Archive

[Archive path map](archive/path_map.json) records original path, current path
and SHA-256 for 25 loose trial/diagnostic outputs and source-code snapshots.
File contents were preserved. Old paths inside immutable historical JSON resolve
through this map; current Markdown links were updated. The archived former
README is a historical snapshot and may contain superseded plans or defaults.

Review labels matter: AI-assisted scores are not independent student judgments;
deterministic guard/rendering results are not generated-answer accuracy.
