# Local Gemma RAG development check - November 27, 2026

Pipeline: MiniLM retrieval over four chunks from three downloaded Duke pages, followed by local Ollama `gemma3:4b` generation. Settings are in `models/gemma3.json`; installed runtime and model digest are in `gemma_environment.json`.

| Question | Observed behavior | Total pipeline time |
| --- | --- | --- |
| Where can I get free tutoring? | Answer identified ARC and cited the Academic Resources passage. Manually checked: supported by the retrieved text. | 30.3 seconds |
| What does ECE 230L cover? | Answer described semiconductor devices, circuits, and lab work, with a citation to ECE 230L. Manually checked: supported by the retrieved text. | 18.8 seconds |
| What is the deadline to change my grading option? | Explicit insufficient-evidence response, with no citations attached. The corpus has no applicable deadline policy. | 17.3 seconds |

Full run records are `gemma_tutoring.json`, `gemma_course.json`, and `gemma_missing_evidence.json`. Timings come from the application timer and include retrieval model loading, retrieval, the local generation request, and output validation; Python process startup before that timer is excluded. Timings are single observations, not a benchmark.

The first-ever request hit the initial 180-second client timeout during model startup/warm-up. Ollama subsequently reported the model loaded on GPU. The client timeout was increased to a configurable 600 seconds, its timeout message was clarified, and the three checks were rerun successfully. The failed startup request is not included in the table.

All ten automated tests passed. This is a tiny, manually inspected development check, not a held-out evaluation or proof of reliable refusal or grounding. Citation validation only verifies that citation numbers refer to supplied passages; it does not verify that every claim follows from those passages. The current collection lacks detailed grading and registration policies. No multi-turn conversation or UI is implemented.
