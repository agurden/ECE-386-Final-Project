# Two substantive input-quality controls

The preprocessing work addresses model-input overflow from PDF/form text and
cross-service contamination in HTML. The comparisons below measure those
controls separately from the custom retrieval algorithm. Duke authored the
source material; this project constructed the local dataset and its processing.

## 1. PDF/form text can exceed a tokenizer budget despite short word windows

Dense course codes and form fields can produce many subword tokens. A 120-word
window is not necessarily short enough for MiniLM's configured 256-token input.
The original word-only pipeline could therefore fail the indexer's length check;
allowing a library to truncate silently would discard source material instead.

`src/ingest.py:fit_token_budget` uses tokenizer offsets to split only oversized
windows, with overlapping retained spans. The indexer checks lengths again.
The December 6 analysis used all current local sources, the same cached tokenizer,
120-word/24-word-overlap windows, and the existing 256-token fitting method.

| Input-validity measurement | Word windows only | After token fitting |
|---|---:|---:|
| Windows | 17,159 | 17,480 |
| Over the 256-token budget | 197 | 0 |
| Maximum tokens in a window | 2,559 | 256 |

This establishes removal of input-length violations, not an increase in answer
accuracy. The project neither retrained MiniLM nor silently clipped these inputs.
The model architecture's position capacity and its sentence-embedding wrapper's
configured input limit are different settings; the analysis uses the latter.

Evidence: `src/analyze_preprocessing.py`, `results/preprocessing_impact/summary.json`,
and `results/preprocessing_impact/oversized_examples.json`.

## 2. One HTML page can contain different services and signup procedures

The ARC Getting Started page includes both Peer Tutoring/SAGE and Study Connect.
The earlier full-page extraction allowed a different service's form to appear
as the tutoring signup route. The collector now accepts an explicit CSS exclusion
for that separate accordion while retaining shared tutoring eligibility content.
It also preserves action-link destinations. Full HTML remains available.

An isolated extraction comparison used the same saved HTML, parser and link
settings, with only the configured exclusion switched on or off:

| Content check | Full main content | Scoped tutoring content |
|---|---|---|
| Study Connect mentions | 1 | 0 |
| Peer Tutoring Penji URL retained | Yes | Yes |
| Current-course enrollment condition retained | Yes | Yes |

Evidence: `src/collect_resources.py:extract_main`,
`data/tutoring_signup_seeds.json`, and the saved `unscoped_arc.txt`, `scoped_arc.txt`
and `summary.json` in `results/preprocessing_impact/`.

The earlier real-model outputs provide a qualitative before/after example:
the mixed page produced the wrong signup procedure; the final scoped/hybrid
pipeline gave Penji/Duke-email access with the course-enrollment condition. See
`results/tutoring_signup_fix.md`, including its failed intermediate attempts.
Source collection and retrieval ranking also changed in that historical repair,
so its answer improvement cannot be attributed to extraction alone.

## Other processing and limits

The bulletin collector also uses font/position-based entity boundaries and spatial
reading order to associate descriptions with the right courses, and carries
continuation headings across pages. Context preparation can restore HTML lists
only after exact word-sequence verification. These are useful engineering measures;
they do not prove that every PDF table or policy condition is interpreted correctly.

The preprocessing-impact claim concerns these input-quality controls. The custom
RAG claim concerns chunk selection, hybrid scoring and entity-aware reranking;
the same code is not being relabeled as several independent ML achievements.
