# Retrieval resource reuse

December 5, 2026. This change addresses repeated model/index loading in terminal
chat. It changes resource lifetime, not the source corpus, ranking or answer model.

## Change

The old `search` function reparsed the index JSON, reconstructed the NumPy matrix
and called `load_model` for every question. It now loads these resources lazily
and retains one resource bundle per Python process. Later questions still obtain
new query embeddings and perform the same BM25/dense fusion and evidence selection.
Gemma still generates each answer. No question or answer cache was introduced.

Resolved paths, modification/creation timestamps and sizes form the resource key.
Changed retrieval files cause reloading and full chunk-hash verification. Changes
during initialization/retrieval raise an error instead of returning old evidence.
An invalid index can be rebuilt and retried without restarting. `/clear` clears
question/answer history while retaining the expensive retrieval resources.

## Real retrieval check

`retrieval_resource_reuse.json` records actual CPU searches using cached MiniLM
files in offline mode. It makes no Ollama/Gemma calls. All searches use top-k 3,
the unchanged 17,480-chunk index and the existing hybrid ranking.

| Call | Question | Retrieval duration |
|---|---|---:|
| First load | How do I sign up for free tutoring at Duke? | 89.4746 s |
| Reused resources, different question | How can I reset my NetID password? | 2.1839 s |
| Reused resources, repeated question | How do I sign up for free tutoring at Duke? | 2.1648 s |

Resource cache: **one miss, two hits, one retained bundle**. Each selected passage
list produced exactly the same `build_messages` result as its earlier saved case
in `tutoring-signup-final.json`. This verifies unchanged answer-model inputs for
these examples; it does not establish correct answers or broader accuracy.

The first duration includes imports, model loading, index parsing, matrix
construction, validation and search. The two later timings exclude that startup.
This is a first-use/reuse observation, not a controlled old-versus-new throughput
benchmark or a claim that caching alone explains the entire timing difference.
It must not be compared directly with the student's 149.8-second full chat turn.
Generation, follow-up rewriting, hardware load and Gemma's own startup add time.
The first ordinary retrieval in a new process can still be slow.

## Checks and use

All **83 software tests pass**. Four new regressions cover load-once/query-each-time,
stale chunks plus rebuild recovery, replacement of a valid index, and a source
change while a question is being embedded. Existing course/cohort, citation and
conversation tests still pass. Saved artifact hashes identify the checked code,
index, chunks and config. No reserved evaluation questions were used.

Restart the running chat to load the code:

```powershell
.\.venv\Scripts\python.exe src/chat.py
```

After first retrieval, subsequent questions should no longer print another
MiniLM weight-loading bar unless files change. An index rebuild is unnecessary
for this code-only change. Source/citation quality limitations from the preceding
checks remain; this step makes no factual-accuracy improvement claim.
