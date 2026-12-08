# Embedding retrieval baseline

## December 5: graduation and major context

Program matching now recognizes short names derived from official catalog
`Program Code` fields, while preserving BS/AB and major/minor/certificate
distinctions. Matching departmental degree-planning pages can supply general
requirements and free electives missing from the bulletin's major-only list.
Requirement bundles start at `Academic Requirements` or `Degree Requirements`
when those headings exist. Sample plans and archived-document sections are
excluded after a degree-requirement section; omitted prefix/suffix flags are
separate from `context_incomplete`, which still reports a budget-truncated section.

Recognized broad graduation-credit questions retrieve complete school-level
credit/general-requirement policies instead of incidental totals in special
program rules. For an unspecified entry cohort, a matching general departmental
overview allows retrieval to omit cohort-specific checksheets and unrelated
fillers. An explicit entry term retains cohort filtering and specific editions;
without a general overview, cohort-specific sources remain eligible and unresolved.
`top_k` is an upper bound, so these searches can return fewer bundles.

These are source-selection heuristics, not an authority classifier or degree
audit. No graduation counts or ECE curriculum answers are encoded in the code.
This retrieval-only step kept the embedding index, corpus, Gemma model and
answer prompt unchanged. A later combined profile adds verified list formatting
and Gemma 3 12B; see `docs/context_layout.md`. Better evidence does not guarantee
complete generated answers. See
`results/degree_breakdown_check.md` for real-output checks and failed experiments.

## December 5: resource reuse

`search` now lazily caches one MiniLM instance, chunk metadata and NumPy embedding
matrix per Python process. Later questions reuse them instead of reparsing the
large JSON index, reconstructing the matrix and reloading weights every turn.
New query embeddings, BM25/fusion ranking and Gemma answers are computed each time.
Conversation history is separate; clearing it retains the retrieval resources.

Resolved file paths plus timestamps and sizes identify the cached resources.
Normal chunk edits/index rebuilds cause a reload, including full chunk-hash
validation. Files are checked again after loading and retrieval to reject a
concurrent change. Failed initialization is not cached. Only one resource bundle
is retained, so querying another index replaces the previous bundle.

No corpus, vector values, ranking parameters or answer prompts changed in this
step. First-use imports/model loading and cold Gemma initialization still take
time. See `results/retrieval_resource_reuse.md` for retrieval-only timings and
same-prompt checks; they are separate from total chat latency and answer quality.

## December 4: hybrid ranking and service boundaries

Current retrieval combines MiniLM cosine ranks with BM25 keyword ranks over each
window's title and text. The fixed BM25 parameters are k1=1.2 and b=0.75. Reciprocal
rank fusion sums 1/(60+rank) from each ranking instead of adding incompatible score
scales. Stopwords are removed from lexical queries/documents. No matching lexical
terms falls back to dense ordering. Exact course/program priorities and known
cohort filtering still precede final selection; the same context caps apply.

`score` remains the original cosine similarity for audit. `ranking_score`,
`lexical_score`, and `retrieval_method` identify the hybrid order. None establishes
truth, citation entailment or calibrated confidence. This changes ordinary RAG
retrieval, not the language-model prompt, model weights or answer generation.

A tutoring signup failure exposed a missing official instruction page and
unrelated dense matches. The new ARC source retains action links and excludes
the separate Study Connect signup accordion while retaining shared guidelines.
The collector's optional `exclude_selector` supports that curated boundary;
complete downloaded HTML remains available. See `results/tutoring_signup_fix.md`.

The earlier top-k 3/5/8 sweep used the preceding dense/entity ranking and corpus.
Its results remain historical evidence; top-k 3 is carried forward, not newly
shown optimal for this hybrid pipeline. Reserved questions remain unused.

## November 28 retrieval improvement

The same MiniLM index now supports an entity-priority reranker. Exact normalized
course identifiers in source headings (for example ECE230L versus ECE 230L) rank
ahead of semantic matches; substring matches to other course numbers do not.
Duplicate direct descriptions for the same requested code do not consume multiple
result slots. General questions still use cosine ordering.
Ordinary searches retain multiple useful windows from the same source; only
expanded course/program bundles suppress already-included groups.

For requirement questions, an exact named bulletin program heading takes priority
when all its words, including degree/minor/certificate designation, occur in the
question. This deliberately conservative lexical rule is not a synonym resolver.
Matched course and program records expand to their ordered source windows,
including continuation pages with identical catalog heading, kind, academic year
and cohort. Other evidence stays at its original embedding-window size. Known
cohort filtering still applies before selection; unknown applicability is unresolved.

Expansion removes exact suffix/prefix overlap up to 80 words and stops before
exceeding 1,100 words per expanded bundle or 1,700 words total. It does not truncate
a window to fit. `context_incomplete` signals omitted windows; word limits are
heuristics, not a guarantee that every possible prompt fits every language model.
`top_k` now counts evidence bundles, so this is not equal-context Recall@3 versus
the old three-window baseline. Report the increased context with any comparison.
`evidence_parts` records every included chunk, source URL and PDF page; the
bundle's primary metadata comes from its first included window. Multi-page
citations are printed with their page list and retained in JSON.

No embeddings or model weights are changed, so rebuilding the index is unnecessary.
The first expanded-context trial hit the previous 384-token generation cap on a
long requirements answer. The default Gemma output cap is now 1,024 tokens; the
context window remains 4,096. Compare the separately saved reruns with their
actual configuration metadata, rather than attributing all changes to retrieval.
This does not fix conflicting sources or guarantee correct prerequisite logic or
complete generated answers. Compare saved development runs before attributing
improvement to these retrieval rules.

Model choice: `sentence-transformers/all-MiniLM-L6-v2`, a compact pretrained sentence embedding model. This is a practical baseline, not a claim of state-of-the-art performance or a conclusion from Duke-specific evaluation. It runs locally on CPU; it does not generate answers or receive additional training here.

References: [model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), [Sentence Transformers semantic search](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html).

The pipeline embeds saved chunks once, saves their vectors and citation metadata in a JSON index, embeds each question with the same model, and ranks chunks by cosine similarity. The vectors are normalized so a dot product computes cosine similarity. Exact comparison against every chunk is appropriate for this tiny corpus; no vector database is needed.

Update after catalog expansion: the corpus is now much larger. Exact search is retained as a baseline. Index builds reuse unchanged-text vectors for the same model identifier and verify that chunk files did not change during construction. Use `--fresh` after a same-name model-weight change. CPU inference uses four PyTorch threads to avoid an oversized laptop thread pool. Collection and token fitting do not guarantee retrieval relevance: entity-aware/hybrid retrieval and cohort filtering remain evaluation targets.

Later in the expansion pass, explicit entry-term parsing and known-cohort compatibility filtering were added. Unknown cohort labels remain eligible but unverified. Because mixed-cohort webpages still caused an incorrect ECE handbook recommendation, explicit ECE handbook-selection questions now route to verified cover metadata rather than asking Gemma to choose an edition. This is limited source routing, not universal cohort-aware degree planning. See `results/catalog_resource_check.md`.

Use the project virtual environment from the root folder:

```powershell
.\.venv\Scripts\python.exe src/retrieve.py build
.\.venv\Scripts\python.exe src/retrieve.py search "Where can I get free tutoring?"
.\.venv\Scripts\python.exe src/retrieve.py search "What does ECE 230L cover?"
```

The first build downloads model weights. Subsequent runs can use the local model cache. To recreate the environment: `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

To compare a compatible Sentence Transformers text embedding model, build a separate index with `--model MODEL_NAME --index data/indexes/comparison.json`. Search with the same `--index` path; search reads the model name from the saved index. Model changes always require rebuilding embeddings. The code checks token lengths and stops instead of silently discarding text that exceeds the selected model's input limit.

Similarity is not an answer-confidence probability. Search always ranks something, even for an unrelated question. This step does not decide whether evidence is sufficient and does not generate answers. Check whether the actual retrieved passage supports the question; refusal behavior will be added with generation and evaluated separately.

Development checks should include tutoring, each included course, and a question whose evidence is absent (for example a detailed grading-policy question). These are development examples, not a held-out evaluation set. Comparing models later should use the same reviewed questions, expected evidence, and retrieval metric, such as Recall@3.

Completed development checks are recorded in `results/retrieval_smoke_check.md`. Installed dependency versions are recorded in `requirements-lock.txt`; on the same platform and Python version, use `-r requirements-lock.txt` instead of `-r requirements.txt` to install those exact versions.
