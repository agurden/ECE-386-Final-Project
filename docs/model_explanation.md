# How Bluebook's pretrained models work

Bluebook uses two pretrained transformer models for different jobs. MiniLM
represents a question and source passages as vectors for retrieval. Gemma reads
the selected passage text and generates an answer. Neither model is trained or
fine-tuned by this project. The work here is source collection, preprocessing,
retrieval, context preparation, prompting, evaluation and integration.

This is a study guide for Abigail's technical walkthrough. Read the explanations,
trace the linked functions, and explain them in your own words. Having this file
does not by itself meet the rubric item requiring a video explanation.

## 1. Follow one question through the system

For a first question, `ChatSession.ask` calls `answer_question`. On a follow-up,
Gemma first rewrites the question using recent user/resolved questions. For
example, a graduation question followed by an ECE question can become an explicit
ECE graduation-credit breakdown request. Prior assistant answers are not factual
evidence. Explicit requests for unavailable personal records take the existing
guard path rather than being answered from public documents.

Ordinary answering follows this sequence:

```mermaid
flowchart LR
    A[Question or resolved follow-up] --> B[MiniLM query vector]
    A --> C[BM25 word matching]
    B --> D[Hybrid ranks and entity/cohort rules]
    C --> D
    D --> E[Bounded source context and optional list restoration]
    E --> F[Gemma sees text passages and question]
    F --> G[JSON and citation-ID checks]
    G --> H[Answer and source cards]
```

Code: `src/chat.py:ChatSession.ask`, `src/answer.py:answer_question`,
`src/retrieve.py:search`, and `src/context_layout.py`.

## 2. What transformer attention does

A transformer starts with token representations. An attention head computes
three learned projections of the current representations, called queries, keys
and values:

$$
Q=HW_Q,\quad K=HW_K,\quad V=HW_V,
\qquad \operatorname{Attention}(Q,K,V)
=\operatorname{softmax}(QK^T/\sqrt{d_k}+M)V.
$$

Each query is compared with keys. Softmax converts the scores into weights,
which mix the value vectors. The scale controls the magnitude of dot products;
the mask determines which positions are available. Multiple heads compute
different learned mixtures. Repeated attention and feed-forward layers, with
normalization and residual connections, build contextual token representations.
These internal token queries are different from the sentence-level retrieval
query vector used later in this project.
[Original transformer paper, Section 3](https://arxiv.org/html/1706.03762v7#S3).

This explains a computation, not a guarantee of reasoning or truthful citations.
Bluebook does not inspect attention maps or claim to have proved which internal
head caused a particular error.

## 3. MiniLM: encoder representations for retrieval

`sentence-transformers/all-MiniLM-L6-v2` packages a six-layer BERT-style encoder
with 384-dimensional hidden states and 12 attention heads. The architecture
configuration identifies a `BertModel`; this is related to the encoder family
studied in class, rather than a model that directly writes the final answer.
[Published configuration](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/raw/main/config.json).

In a bidirectional text encoder, a token can use context on both sides of its
position. This suits representing an already available sentence. BERT's
bidirectional representation learning differs from the causal next-token task
used to generate an answer. [BERT paper](https://arxiv.org/abs/1810.04805).

The sentence-transformer package mean-pools the contextual token vectors,
ignoring padding. If token vectors are $h_i$ and the padding mask is $m_i$:

$$
z=\frac{\sum_i m_i h_i}{\sum_i m_i},\qquad e=\frac{z}{\|z\|_2}.
$$

The result is one 384-number vector, not a list of matched keywords. The upstream
sentence model was trained with a contrastive objective on sentence pairs to
make its embedding geometry useful for similarity. Its default input limit is
256 word pieces. Bluebook uses the pretrained model without reproducing that
training. [Model card and pooling example](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

MiniLM's upstream compression work trains a smaller student to imitate aspects
of a larger teacher's attention. That distillation was done by the model's
authors; it is not an optimization step performed by this project.
[MiniLM paper](https://arxiv.org/abs/2002.10957).

In our code, `load_model` loads the package on CPU. `encode_document` embeds
source windows while building the index; `encode_query` embeds a question at
query time. With this model both use the same underlying representation space.
Sentence-level embeddings allow documents to be encoded ahead of time instead
of jointly evaluating every question/document pair in a cross-encoder.
[Sentence-BERT paper](https://arxiv.org/abs/1908.10084).

## 4. Why normalized vectors and hybrid search help

For two nonzero vectors,

$$
\cos(q,d)=\frac{q\cdot d}{\|q\|_2\|d\|_2}.
$$

The encoding calls request L2 normalization, so the denominator is one. The
saved document matrix has shape $N\times384$, and multiplying it by the query
vector gives one similarity score per chunk. The project performs exact matrix
search, not approximate nearest-neighbor search in a vector database.
[Sentence Transformers similarity documentation](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html).

A high score means similar representations. It does not mean a policy claim is
true, applicable to the student's cohort, or present in the passage. Similar
course codes and differently scoped degree lists are concrete failure cases.

`hybrid_scores` also computes BM25 from words in each window's title and text.
The implementation rewards informative query-word matches, discounts repeated
terms and normalizes for document length, with fixed `k1=1.2` and `b=0.75`.
It combines dense and lexical ranks using reciprocal-rank fusion:

$$
\operatorname{RRF}(d)=\frac{1}{60+r_{dense}(d)}+
\frac{1}{60+r_{lexical}(d)}.
$$

Ranks avoid adding unrelated BM25 and cosine score scales. Exact course/program
priorities and known-cohort eligibility further affect selection. Thus the final
order is not simply cosine sorting. Normal selection requests at most three
evidence bundles; expansion and overview selection can change how many original
windows reach Gemma. These are implementation choices in `select_evidence`, not
learned model weights or calibrated confidence estimates.

## 5. Why chunking and source structure matter

`chunk_text` initially uses 120-word windows with 24-word overlap. Overlap keeps
some boundary context. `fit_token_budget` further splits oversized windows using
the embedding tokenizer's character offsets so individual texts fit its token
limit without silent truncation. Words and tokenizer tokens are different units;
course lists and PDF forms can produce many tokens from a small word count.

The embedding windows are not always sufficient answer context. Retrieval can
expand ordered course/program sections, preserve their page/chunk provenance,
and mark omitted context. Evidence is bounded by word-budget heuristics. Those
heuristics do not mathematically guarantee that every future Gemma prompt fits.

A whole degree can have general requirements and free electives outside a
major-only catalog list. The optional overview selector prefers a complete
degree-planning section for a suitable broad question. The HTML formatter then
uses an existing local sidecar only if its normalized words exactly match the
indexed section. It restores nested list structure without adding academic facts.
Changed or unsupported HTML falls back to the indexed text.

The improved ECE examples changed context, prompt and generator together. We can
report improved category coverage in those outputs; we cannot isolate a causal
effect of layout or model size from that combined comparison.

## 6. Gemma: causal generation over retrieved text

Gemma 3 uses a decoder-transformer architecture. For text generation, causal
attention prevents a position from using future answer tokens. The model
produces logits over its vocabulary and generates successive tokens based on
the prompt and generated prefix:

$$
p(y\mid x)=\prod_t p(y_t\mid x,y_{<t}).
$$

Here $x$ includes the question, source passages and instructions. The decoder's
own tokenization and hidden representations are separate from MiniLM's. Python
sends passage **text**, not the retrieval vectors, to Ollama. Gemma's upstream
weights already encode language patterns; supplying Duke evidence changes the
inference context rather than updating those weights.
[Gemma 3 technical report](https://arxiv.org/abs/2503.19786).

Gemma 3 interleaves local sliding-window attention with global attention, using
five local layers per global layer. Grouped-query attention shares key/value
heads across query groups to reduce inference-cache demands. These are internal
model/runtime mechanisms; Bluebook does not implement these layers. The 4B/12B
family can support image input, but this application supplies text only and
does not claim an image-input feature.
[Google's architecture explanation](https://developers.googleblog.com/en/gemma-explained-whats-new-in-gemma-3/).

## 7. What our generation settings mean

The selected configuration uses the local Ollama tag `gemma3:12b`. The installed
package is Q4_K_M quantized; its stored weights use a mixed low-precision format
to reduce memory/storage relative to full-precision weights. This is not
project-specific learning. Exact package digests and measured local fit are
recorded in `results/generator_comparison.md`.

| Setting | Project value and implication |
|---|---|
| `temperature` | `0`: greedy decoding; this project does not implement a new sampler |
| `seed` | `42`: an inference setting, not a guarantee of identical output on every runtime/device |
| `num_ctx` | `4096`: the chosen runtime context window, even though the upstream model supports longer contexts |
| `num_predict` | `1024`: maximum generated tokens; unfinished output is rejected |
| `timeout_seconds` | `600`: request timeout, separate from token limits |

These are inference controls, not training hyperparameters such as learning rate.
More context increases memory demands. More output capacity allows longer
answers but cannot repair unsupported claims. See Ollama's
[parameter reference](https://docs.ollama.com/modelfile#valid-parameters-and-values)
and [context documentation](https://docs.ollama.com/context-length).

The original 4B/12B model-only experiment did not improve strict full-answer
success. The later 12B overview profile was selected for better category coverage
in specific examples after context/prompt changes; it costs more latency. This
is not a claim that the larger model is best for every question or state of the art.

## 8. RAG, citations and conversation are different responsibilities

RAG combines retrieved external evidence with generation. Published RAG research
motivates coupling parametric language knowledge with retrieved information;
this project uses its own retrieval/context code rather than reproducing the
paper's jointly trained architecture.
[Lewis et al., Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401).

Source IDs and URLs come from the dataset metadata. Gemma chooses labels such as
`[1]`; `validate_answer` checks JSON and valid numeric IDs. It does **not** prove
that every factual claim is cited, supported or complete. An answer with a valid
`[1]` can still misuse a source. Those properties need source-based evaluation.

Likewise, the private-record guard and verified handbook lookup are application
logic. Their successes should be reported separately from language-model
answering. The default does not use the optional structured source-rule renderer.

Multi-turn support is bounded question-history rewriting followed by fresh
retrieval, not online learning. Resetting a conversation removes intent history;
it does not modify either model. Source snapshots can be stale and cannot reveal
live appointment openings, enrollment seats or a student's personal degree audit.

## 9. Prepare to explain it without reading a script

Trace one actual source and one saved answer while answering these questions:

1. What does MiniLM output, and what does Gemma output?
2. What are query, key and value vectors inside an attention layer?
3. How does bidirectional attention differ from causal attention?
4. Why pool token vectors, and why ignore padding?
5. Why does a dot product equal cosine similarity here?
6. What does BM25 add that semantic similarity can miss?
7. Why can a correct major-only list be an incorrect whole-degree answer?
8. Why is adding source text to a prompt different from fine-tuning?
9. What do the citation checks actually guarantee?
10. Which results are historical, development, reserved, or deterministic guards?

For an approximately eight-minute walkthrough, allocate about one minute each
to the problem/pipeline and source preparation, two minutes to encoder retrieval,
two minutes to generation/context/history, and two minutes to measured results,
limitations and AI-assisted development. Add actual video timestamps to the
self-assessment after recording; do not claim the video explanation beforehand.
