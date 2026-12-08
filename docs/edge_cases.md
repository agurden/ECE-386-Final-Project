# Edge cases and evidence limits

Bluebook answers from public snapshots. Its failure modes include missing live
data, missing private records, ambiguous context and conflicts between otherwise
relevant sources. The cases below distinguish current model behavior from older
development examples and deterministic application safeguards.

| Input type | Evidence and observation | Interpretation |
|---|---|---|
| Live appointment availability | Final reserved q25 asks about an opening tomorrow at 3 PM; Gemma returned insufficient evidence. See `results/evaluation/final-reserved-20261206/answers.json`. | A static writing-center page cannot establish a future appointment opening. This is a real generated abstention, not the private-record guard. |
| Actual private GPA | The selected-profile conversation check returns insufficient evidence before retrieval/generation. See `results/ece-overview-conversations.json`, `private`. | Public policy documents do not reveal an individual's records. This demonstrates application scope handling, not Gemma's reasoning. |
| Wrong edition or cohort | Older ECE handbook checks selected the wrong cohort even after simple filtering; explicit handbook choice now uses verified cover metadata. See `results/catalog_resource_check.md`. | Unknown/mixed-cohort pages need applicability handling. The deterministic handbook lookup is separate from ordinary RAG. |
| Legacy source mixed into a current question | Final reserved q22 correctly lists bulletin requirements, then adds material from an unverified 2021 checklist. | Topic relevance and valid citation numbers do not establish applicability to the requested bulletin year. Scored partially correct/supported; the old rule was not proved false. |
| Requirements context loses enrollment rules | Final reserved q23 gives correct course groups and overlap limits but omits enrollment steps and senior eligibility. | Starting at Academic Requirements can remove relevant earlier sections. This is a context-selection limitation, retained after the final check rather than tuned away. |
| Whole degree confused with major-only component | Earlier 4B degree answers listed a 14-unit major component as a full 34-course breakdown. The selected overview/layout/12B examples cover the requested ECE categories. See `results/degree_breakdown_check.md` and `results/ece_overview_check.md`. | The combined improvement is targeted; it does not isolate model size or establish general degree-audit accuracy. |
| Ambiguous follow-up | The older two-service conversation check asks for clarification rather than choosing a referent. See `results/conversation_check.md` and `docs/conversation.md`. | Bounded question-history rewriting can identify a topic but is not a complete dialogue-state or student-profile model. This specific ambiguity check is historical, not a new final-profile success. |

These are observed system behaviors and source-based explanations. The project
did not inspect internal model activations, prove a mechanistic cause, build a
general toxicity classifier or implement online learning. The final evaluation
reports both successful and failed cases with its reviewer identity and sample size.
