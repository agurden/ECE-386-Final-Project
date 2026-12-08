"""Build a small embedding index or inspect retrieved evidence."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, embedding retrieval step.
import argparse
import hashlib
import json
import math
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
try:
    from .scope import cohort_allows, entry_term
except ImportError:
    from scope import cohort_allows, entry_term

DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, tutoring signup evidence repair.
QUERY_STOPWORDS = set('a an and are as at be by can do does for from get how i in is it me my of on or that the this to up what when where which with you your duke university'.split())


def lexical_terms(text):
    """Literal word matching complements semantic embeddings; no service routes."""
    return [t for t in re.findall(r'[a-z0-9]+', text.casefold())
            if len(t) > 1 and t not in QUERY_STOPWORDS]


def hybrid_scores(question, chunks, dense_scores):
    """BM25 + dense reciprocal-rank fusion, with fixed conventional constants.

    BM25 rewards query words in text/title, with length normalization (b=.75)
    and diminishing returns for repetition (k1=1.2). RRF sums 1/(60+rank),
    avoiding direct addition of incomparable cosine and BM25 score scales.
    Titles give later windows the topic that fixed-size chunking can omit.
    Neither score establishes factual support or answerability.
    """
    terms = set(lexical_terms(question))
    if not terms:
        return list(dense_scores), [0.0] * len(chunks)
    docs = [Counter(lexical_terms(c.get('title', '') + ' ' + c['text'])) for c in chunks]
    lengths = [sum(d.values()) for d in docs]
    average = sum(lengths) / max(1, len(lengths)) or 1
    idf = {t: math.log(1 + (len(docs) - sum(t in d for d in docs) + .5) /
                       (sum(t in d for d in docs) + .5)) for t in terms}
    lexical = [sum(idf[t] * d[t] * 2.2 /
                   (d[t] + 1.2 * (.25 + .75 * length / average))
                   for t in terms if d[t]) for d, length in zip(docs, lengths)]
    if not any(lexical):
        return list(dense_scores), lexical
    fused = [0.0] * len(chunks)
    for values in (dense_scores, lexical):
        ordered = sorted(range(len(chunks)), key=lambda i: float(values[i]), reverse=True)
        for rank, i in enumerate(ordered, 1):
            if values is lexical and lexical[i] <= 0:
                break
            fused[i] += 1 / (60 + rank)
    return fused, lexical


# AI-generated with OpenAI Codex; see ATTRIBUTION.md, retrieval improvements.
def course_codes(text):
    """Normalize ECE230L/ECE 230L without matching 230L9 or 2300L."""
    return {a.upper() + b.upper() for a, b in
            re.findall(r'\b([A-Za-z&]{2,12})\s*(\d{2,3}[A-Za-z]{0,2})\b', text)
            if a.upper() not in {'FALL', 'SPRING', 'SUMMER'}}


def heading_matches(question, chunk, aliases=()):
    if chunk.get('catalog_kind') != 'program':
        return False
    heading = chunk.get('catalog_heading', '')
    words = set(re.findall(r'[a-z]+', heading.lower()))
    query = set(re.findall(r'[a-z]+', question.lower()))
    if words and words <= query:
        return True
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, degree-breakdown context.
    # Match official catalog acronyms without requiring the student to spell out
    # the full name or degree abbreviation. Keep explicit degree variants apart.
    degrees = {'bs', 'ab', 'ba', 'bse', 'bfa'}
    if query & degrees and words & degrees and not (query & words & degrees):
        return False
    requested = query & {'minor', 'certificate', 'major'}
    if not requested and query & {'degree', 'graduation', 'graduate', 'bachelor'}:
        requested = {'major'}
    kind = 'minor' if 'minor' in words else 'certificate' if 'certificate' in words else 'major'
    if requested and kind not in requested:
        return False
    qualifiers = {'concentration', 'track', 'specialization'}
    if (words & qualifiers) - query:
        return False
    name = words - degrees - {'and', 'of', 'the', 'minor', 'certificate', 'major'}
    return bool(name) and (name <= query or bool(set(aliases) & query))


def catalog_aliases(chunks, groups):
    """Derive short names from source Program Codes, not a hand-written major map."""
    aliases = {}
    for group, members in groups.items():
        if chunks[members[0]].get('catalog_kind') != 'program':
            continue
        names = set()
        for i in members:
            for code in re.findall(r'Program Code:\s*(U-[A-Z0-9&-]+)', chunks[i]['text']):
                parts = code.rstrip('-').split('-')
                if len(parts) >= 3 and parts[-1] in {'BS','AB','BA','BSE','BFA','MINOR','MIN','CERT'}:
                    names.add('-'.join(parts[1:-1]).casefold())
        aliases[group] = names
    return aliases


def evidence_group(chunk):
    if chunk.get('catalog_heading'):
        return ('catalog', chunk.get('academic_year'), chunk.get('catalog_kind'),
                chunk['catalog_heading'], chunk.get('cohort'))
    return ('source', chunk.get('source_id'))


def select_evidence(question, chunks, scores, top_k):
    """Rerank by exact entity, then expand bounded context without re-embedding.

    top_k counts evidence bundles, not original embedding windows. The original
    chunk IDs/pages remain in evidence_parts for tracing multi-page citations.
    """
    target = entry_term(question)
    eligible = [i for i, c in enumerate(chunks) if cohort_allows(c.get('cohort'), target)]
    codes = course_codes(question)
    requirements = bool(re.search(r'\b(requirements?|required|prerequisites?|graduat\w*|degree|credits?|breakdown)\b', question, re.I))
    program_query = requirements and (not codes or bool(re.search(r'\b(major|minor|certificate|degree)\b',question,re.I)))
    groups = {}
    for i in eligible:
        groups.setdefault(evidence_group(chunks[i]), []).append(i)
    aliases = catalog_aliases(chunks, groups) if program_query else {}
    matched = {g for g in aliases if heading_matches(question, chunks[groups[g][0]], aliases[g])}
    # Broad graduation questions need whole school policies, rather than isolated
    # occurrences of a credit total inside transfer or special-program rules.
    broad_credit_words = set('many credits credit needed need required requirements requirement graduate graduation course courses number total undergraduate degree earn bachelor bachelors graduating student students'.split())
    general_graduation = (not matched and not codes and
                          bool(re.search(r'\bgraduat\w*\b', question, re.I)) and
                          set(lexical_terms(question)) <= broad_credit_words)
    overview_groups = set()
    if general_graduation:
        for group, members in groups.items():
            first = chunks[members[0]]
            heading = first.get('catalog_heading', '')
            opening = first['text']
            if (first.get('catalog_kind') == 'policy' and
                re.search(r'\b(?:course credits?|general requirements)\b', heading, re.I) and
                re.search(r'\bgraduat\w*\b', opening, re.I) and
                re.search(r'\bcourse credits?\b', opening, re.I)):
                overview_groups.add(group)

    def program_match(chunk):
        if evidence_group(chunk) in matched:
            return True
        # A degree-planning page can carry the general-education/free-elective
        # portion missing from a major-only bulletin list. Match its named program.
        title = chunk.get('title', '')
        if not matched or chunk.get('catalog_kind') or not re.search(r'\b(degree|requirements?|curriculum|planning|checksheets?)\b', title, re.I):
            return False
        title_words = set(re.findall(r'[a-z]+',title.casefold()))
        if title_words & {'graduate','masters','doctoral','phd'}:
            return False
        query_words = set(re.findall(r'[a-z]+', question.casefold()))
        degrees = {'bs','ab','ba','bse','bfa'}
        if query_words & degrees and title_words & degrees and not (query_words & title_words & degrees):
            return False
        if (title_words & {'minor','certificate'}) - query_words:
            return False
        for g in matched:
            heading = chunks[groups[g][0]]['catalog_heading']
            name = set(re.findall(r'[a-z]+',heading.casefold())) - {'and','of','the','bs','ab','ba','bse','bfa','minor','certificate'}
            # Generic page titles can omit the department. The opening source
            # window provides its named-program scope (not arbitrary later mentions).
            opening = chunks[groups[evidence_group(chunk)][0]]['text']
            scope_words = title_words | set(re.findall(r'[a-z]+',opening.casefold()))
            if aliases[g] & title_words or (name and name <= scope_words):
                return True
        return False
    # Rank only cohort-eligible documents; excluded editions must not affect ranks.
    general_plans = {g for g, members in groups.items()
                     if not chunks[members[0]].get('catalog_kind') and program_match(chunks[members[0]]) and
                     any(re.search(r'\bDegree Requirements\b', chunks[j]['text']) for j in members)}
    fused, lexical = hybrid_scores(question, [chunks[i] for i in eligible], [scores[i] for i in eligible])
    rank_scores = dict(zip(eligible, fused))
    lexical_by_id = dict(zip(eligible, lexical))

    def priority(i):
        c = chunks[i]
        heading = c.get('catalog_heading', c.get('title', '').split(' - ')[0])
        exact = bool(codes & course_codes(heading))
        program = program_query and program_match(c)
        return (3 if exact else 2 if program and evidence_group(c) in general_plans else 1 if program else 0,
                rank_scores[i], float(scores[i]))

    ordered = sorted(eligible, key=priority, reverse=True)
    if overview_groups:
        ordered = [i for i in ordered if evidence_group(chunks[i]) in overview_groups]
    # For an unqualified overview, prefer evidence that is not restricted to a
    # particular entry cohort. Retain specific editions when no general degree
    # planning overview exists, or the question supplies a term.
    if (matched and target is None and
        not re.search(r'\b(?:fall|spring|summer)\s+20\d{2}\b', question, re.I) and
        any(program_match(chunks[i]) and not chunks[i].get('catalog_kind') and
            not re.search(r'\b(?:fall|spring|summer)\s+20\d{2}\b', chunks[i].get('cohort',''), re.I)
            for i in ordered)):
        ordered = [i for i in ordered if program_match(chunks[i]) and
                   (not general_plans or evidence_group(chunks[i]) in general_plans or
                    chunks[i].get('catalog_kind') == 'program') and
                   not re.search(r'\b(?:fall|spring|summer)\s+20\d{2}\b', chunks[i].get('cohort',''), re.I)]
    selected, seen, seen_courses = [], set(), set()
    remaining_words = 1700
    for i in ordered:
        seed = chunks[i]
        group = evidence_group(seed)
        exact_codes = codes & course_codes(seed.get('catalog_heading', seed.get('title', '').split(' - ')[0]))
        if exact_codes and exact_codes <= seen_courses:
            continue
        expand = bool(exact_codes) or (program_query and program_match(seed)) or group in overview_groups
        if group in seen:
            continue
        if expand:
            seen.add(group)
        members = groups[group] if expand else [i]
        section_start = None
        section_end = None
        section_name = None
        prefix_omitted = False
        suffix_omitted = False
        if program_query and expand and group not in overview_groups:
            heading = 'Academic Requirements' if seed.get('catalog_kind') == 'program' else 'Degree Requirements'
            for position, j in enumerate(members):
                marker = re.search(r'\b' + heading + r'\b', chunks[j]['text'])
                if marker:
                    prefix_omitted = position > 0 or marker.start() > 0
                    members = members[position:]
                    section_start = marker.start()
                    section_name = heading
                    break
            if section_name == 'Degree Requirements':
                for position, j in enumerate(members):
                    offset = section_start if position == 0 else 0
                    end = re.search(r'\b(?:Sample Programs?|Check ?[Ss]heets?|Flowcharts?|Undergraduate Contacts|Handbook Archives)\b', chunks[j]['text'][offset:])
                    if end:
                        end_offset = offset + end.start()
                        suffix_omitted = True
                        if end_offset == 0:
                            members = members[:position]
                        else:
                            section_end = (j, end_offset)
                            members = members[:position + 1]
                        break
        # Group order follows the original source/page/chunk order in the index.
        cap = min(1100 if expand else 240, remaining_words)
        words, parts = [], []
        for j in members:
            text = chunks[j]['text']
            if section_end and j == section_end[0]:
                text = text[:section_end[1]]
            if j == members[0] and section_start is not None:
                text = text[section_start:]
            current = text.split()
            overlap = 0
            for size in range(min(len(words), len(current), 80), 0, -1):
                if words[-size:] == current[:size]:
                    overlap = size
                    break
            addition = current[overlap:]
            if len(words) + len(addition) > cap:
                # Do not silently clip a requirements list mid-window.
                break
            words.extend(addition)
            parts.append({key: chunks[j][key] for key in
                          ('chunk_id', 'source_id', 'title', 'url', 'pdf_url', 'pdf_page') if key in chunks[j]})
        if not parts:
            continue
        seen_courses.update(exact_codes)
        selected.append({**chunks[members[0]], 'score': float(scores[i]), 'text': ' '.join(words),
                         'seed_chunk_id': seed.get('chunk_id'),
                         'evidence_parts': parts, 'context_expanded': expand,
                         'context_incomplete': len(parts) < len(members),
                         'context_section': section_name,
                         'context_prefix_omitted': prefix_omitted,
                         'context_suffix_omitted': suffix_omitted,
                         'ranking_score': rank_scores[i], 'lexical_score': lexical_by_id[i],
                         'retrieval_method': 'entity_priority_then_bm25_dense_rrf'})
        remaining_words -= len(words)
        if len(selected) >= top_k or remaining_words < 120:
            break
    return selected


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_model(name):
    # AI-generated explanation; see ATTRIBUTION.md, December 6 submission preparation.
    # all-MiniLM-L6-v2 is a pretrained six-layer BERT-style encoder. Its packaged
    # mean-pooling step averages non-padding token representations into a 384-D
    # sentence vector. This is inference; this project does not update its weights.
    # Reference: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
    import torch
    from sentence_transformers import SentenceTransformer
    # Bound CPU parallelism: large default thread pools can slow small-transformer
    # inference on laptop CPUs. This is inference tuning, not model training.
    torch.set_num_threads(4)
    return SentenceTransformer(name, device="cpu", trust_remote_code=False)


def check_lengths(model, texts):
    # Refuse silent truncation: word counts are not tokenizer token counts.
    for text in texts:
        count = len(model.tokenizer.encode(text, truncation=False))
        if count > model.max_seq_length:
            raise ValueError(
                f"Text has {count} tokens; model limit is {model.max_seq_length}. "
                "Re-run ingestion with --chunk-size 120 --overlap 24 and rebuild."
            )


def build_index(chunks_path, index_path, model_name=DEFAULT_MODEL, fresh=False):
    raw = chunks_path.read_bytes()
    source_hash = hashlib.sha256(raw).hexdigest()
    chunks = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    if not chunks:
        raise ValueError("No chunks found. Run src/ingest.py first.")
    model = load_model(model_name)
    texts = [chunk["text"] for chunk in chunks]
    check_lengths(model, texts)
    cached = {}
    if index_path.exists() and not fresh:
        previous = json.loads(index_path.read_text(encoding="utf-8"))
        if previous.get("model") == model_name:
            cached = {c["text"]: vector for c, vector in zip(previous["chunks"], previous["embeddings"])}
        del previous
    missing = list(dict.fromkeys(text for text in texts if text not in cached))
    print(f"Reusing {len(texts) - sum(text not in cached for text in texts)} vectors; embedding {len(missing)} distinct new chunks...", flush=True)
    if missing:
        # Documents are embedded independently and saved once. encode_document
        # applies this model's tokenization/encoder/pooling; L2 normalization makes
        # each nonzero vector unit length for later cosine comparison.
        encoded = model.encode_document(missing, normalize_embeddings=True, show_progress_bar=True)
        if fingerprint(chunks_path) != source_hash:
            raise ValueError("Chunks changed during index construction; rebuild with a stable corpus.")
        vectors = encoded.tolist()
        cached.update(zip(missing, vectors))
    if fingerprint(chunks_path) != source_hash:
        raise ValueError("Chunks changed during index construction; rebuild with a stable corpus.")
    payload = {
        "model": model_name,
        "chunks_sha256": source_hash,
        "chunks": chunks,
        "embeddings": [cached[text] for text in texts],
    }
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    print(f"Indexed {len(chunks)} chunks with {model_name}")


# AI-generated with OpenAI Codex; see ATTRIBUTION.md, retrieval resource reuse.
def file_version(path):
    """Cheap invalidation signal for normal source edits and index rebuilds."""
    info = path.stat()
    return info.st_mtime_ns, info.st_ctime_ns, info.st_size


@lru_cache(maxsize=1)
def _search_resources(chunks_path, index_path, versions):
    """Keep one model/index/matrix in this process, shared by successive turns.

    File versions are part of the cache key. A changed file triggers a full
    reload and the original content-hash validation before any evidence is used.
    Failed initialization is not cached. No query, answer, or history is cached.
    """
    index = json.loads(index_path.read_text(encoding="utf-8"))
    if index["chunks_sha256"] != fingerprint(chunks_path):
        raise ValueError("Chunks changed; rebuild the embedding index first.")
    import numpy as np
    model = load_model(index["model"])
    vectors = np.asarray(index["embeddings"])
    if versions != (file_version(chunks_path), file_version(index_path)):
        raise ValueError('Retrieval files changed while loading; retry with a stable index.')
    # Release the parsed nested embedding lists; retain the matrix and metadata.
    return model, index['chunks'], vectors


def search(question, chunks_path, index_path, top_k=3):
    if not question.strip() or top_k < 1:
        raise ValueError("Provide a nonempty question and top-k >= 1")
    chunks_path, index_path = Path(chunks_path).resolve(), Path(index_path).resolve()
    versions = file_version(chunks_path), file_version(index_path)
    model, chunks, vectors = _search_resources(chunks_path, index_path, versions)
    check_lengths(model, [question])
    query = model.encode_query(question, normalize_embeddings=True, show_progress_bar=False)
    # AI-generated explanation; see ATTRIBUTION.md, December 6 submission preparation.
    # The query uses the same frozen encoder as the documents. For N chunks,
    # [N, 384] @ [384] produces N dot products. With L2-normalized vectors,
    # q.dot(d) equals cosine similarity; it is not an answer-confidence probability.
    # BM25/fusion and entity/cohort rules below complement this semantic ranking.
    scores = vectors @ query
    passages = select_evidence(question, chunks, scores, top_k)
    if versions != (file_version(chunks_path), file_version(index_path)):
        raise ValueError('Retrieval files changed during the question; retry with a stable index.')
    return passages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["build", "search"])
    parser.add_argument("question", nargs="?")
    parser.add_argument("--chunks", type=Path, default=Path("data/processed/chunks.jsonl"))
    parser.add_argument("--index", type=Path, default=Path("data/indexes/embeddings.json"))
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Model for building a new index")
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--fresh", action="store_true", help="Recompute all vectors, e.g. after changing model weights under the same identifier")
    args = parser.parse_args()
    try:
        if args.command == "build":
            build_index(args.chunks, args.index, args.model, args.fresh)
        else:
            results = search(args.question or "", args.chunks, args.index, args.top_k)
            print("Retrieved evidence only. Similarity scores are not confidence probabilities.")
            for rank, result in enumerate(results, 1):
                print(f"\n[{rank}] {result['title']} | similarity={result['score']:.3f}")
                print(f"{result['url']} | {result['chunk_id']} | accessed {result['accessed_at']}")
                print(result["text"])
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
