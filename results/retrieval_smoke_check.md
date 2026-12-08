# Retrieval development check - November 27, 2026

Model: `sentence-transformers/all-MiniLM-L6-v2`, CPU inference, no fine-tuning. Four indexed chunks from three sources. Exact normalized-vector dot-product search. Recorded scores rounded to three decimals.

| Development question | Top chunk | Similarity | Inspection |
| --- | --- | --- | --- |
| Where can I get free tutoring? | academic-resources:0000 | 0.341 | Contains ARC free-service and peer-tutoring evidence. |
| What does ECE 230L cover? | ece230l:0000 | 0.359 | Contains that course's description. |
| What is the deadline to change a course to satisfactory unsatisfactory grading? | academic-resources:0001 | 0.235 | Does not support the question. Relevant policy is absent from the corpus. |

These are manually inspected development examples, not a held-out evaluation or evidence that this model outperforms alternatives. Two answerable questions returned supporting evidence at rank one. Retrieval alone still returns a result for the unsupported question; the prototype does not yet implement answer generation or refusal decisions. Do not infer a reliable score threshold from these three examples.

Additional checks: all five unit tests passed in the project virtual environment. Index creation passed the model-specific token-length checks for all four chunks. Installed dependency versions are recorded in `requirements-lock.txt`.
