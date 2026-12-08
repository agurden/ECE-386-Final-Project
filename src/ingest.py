"""Turn reviewed local source text into citation-ready retrieval chunks."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, implementation step 1.
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlparse


def chunk_text(text, chunk_size=200, overlap=40):
    """Split normalized text into word windows with shared context."""
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Require chunk_size > 0 and 0 <= overlap < chunk_size")
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))
        if end == len(words):
            break
        start = end - overlap
    return chunks


def build_chunks(manifest_path, raw_dir, chunk_size=120, overlap=24):
    """Validate source metadata and attach it to every text chunk.

    A Duke hostname is a scope check, not proof that content is authoritative.
    The student must review each page and its saved text before ingestion.
    """
    # Validate options even when the source inventory is empty.
    chunk_text("", chunk_size, overlap)
    sources = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    if not isinstance(sources, list):
        raise ValueError("Source manifest must be a JSON list")
    raw_dir = Path(raw_dir).resolve()
    chunks = []
    seen = set()
    for source in sources:
        for field in ("source_id", "title", "url", "accessed_at", "file"):
            if not isinstance(source.get(field), str) or not source[field].strip():
                raise ValueError(f"Missing or empty source field: {field}")
        source_id = source["source_id"]
        if not re.fullmatch(r"[a-z0-9_-]+", source_id) or source_id in seen:
            raise ValueError(f"Invalid or duplicate source_id: {source_id}")
        seen.add(source_id)
        url = urlparse(source["url"])
        host = (url.hostname or "").lower()
        if url.scheme != "https" or not (host == "duke.edu" or host.endswith(".duke.edu")):
            raise ValueError(f"Expected an HTTPS Duke URL: {source['url']}")
        date.fromisoformat(source["accessed_at"])
        path = (raw_dir / source["file"]).resolve()
        if not path.is_relative_to(raw_dir) or path.suffix.lower() != ".txt":
            raise ValueError("Source file must be a .txt file inside the raw directory")
        texts = chunk_text(path.read_text(encoding="utf-8"), chunk_size, overlap)
        if not texts:
            raise ValueError(f"Source text is empty: {source_id}")
        for index, text in enumerate(texts):
            chunks.append({
                "chunk_id": f"{source_id}:{index:04d}",
                "source_id": source_id,
                "title": source["title"],
                "url": source["url"],
                "accessed_at": source["accessed_at"],
                "text": text,
                **{key: source[key] for key in ("academic_year", "pdf_url", "pdf_page", "cohort", "scope_note", "catalog_kind", "catalog_heading") if key in source},
            })
    return chunks


def fit_token_budget(chunks, tokenizer, max_tokens=256, overlap_tokens=32):
    """Further split only oversized word windows, preserving text and provenance.

    Word counts cannot bound WordPiece counts (PDF forms may contain very long
    underscore runs). Fast-tokenizer character offsets let us retain source text
    instead of decoding/reconstructing it or silently truncating model inputs.
    """
    # AI-generated explanation; see ATTRIBUTION.md, December 6 submission preparation.
    # This is the embedding model's tokenizer. Gemma uses its own tokenizer and
    # a separate context budget; 120 words cannot guarantee 256 WordPiece tokens.
    budget = max_tokens - tokenizer.num_special_tokens_to_add(pair=False)
    if budget <= 0 or not 0 <= overlap_tokens < budget:
        raise ValueError("Invalid token budget or overlap")
    fitted = []
    for chunk in chunks:
        text = chunk["text"]
        if len(tokenizer.encode(text, truncation=False)) <= max_tokens:
            fitted.append(chunk)
            continue
        offsets = tokenizer(text, add_special_tokens=False, return_offsets_mapping=True,
                            truncation=False)["offset_mapping"]
        start, part = 0, 0
        while start < len(offsets):
            end = min(start + budget, len(offsets))
            candidate = text[offsets[start][0]:offsets[end - 1][1]]
            # A substring beginning mid-word may retokenize differently.
            while len(tokenizer.encode(candidate, truncation=False)) > max_tokens:
                if end - start <= 1:
                    raise ValueError("Cannot fit a source span into the model token budget")
                end = start + (end - start) // 2
                candidate = text[offsets[start][0]:offsets[end - 1][1]]
            fitted.append({**chunk, "chunk_id": f"{chunk['chunk_id']}-t{part:03d}", "text": candidate})
            if end == len(offsets):
                break
            start = max(start + 1, end - overlap_tokens)
            part += 1
    return fitted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("data/sources.json"))
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--output", type=Path, default=Path("data/processed/chunks.jsonl"))
    parser.add_argument("--chunk-size", type=int, default=120, help="Words per chunk")
    parser.add_argument("--overlap", type=int, default=24, help="Shared words between chunks")
    parser.add_argument("--fit-model", default="sentence-transformers/all-MiniLM-L6-v2",
                        help="Fast tokenizer used to fit oversized chunks; empty string disables fitting")
    parser.add_argument("--max-tokens", type=int, default=256, help="Embedding model input budget, including special tokens")
    args = parser.parse_args()
    try:
        chunks = build_chunks(args.manifest, args.raw_dir, args.chunk_size, args.overlap)
        word_windows = len(chunks)
        if args.fit_model:
            from transformers import AutoTokenizer
            tokenizer = AutoTokenizer.from_pretrained(args.fit_model, use_fast=True)
            chunks = fit_token_budget(chunks, tokenizer, args.max_tokens)
        if not chunks:
            parser.error("No sources registered. Follow docs/source_collection.md first.")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            "".join(json.dumps(chunk, ensure_ascii=False) + "\n" for chunk in chunks),
            encoding="utf-8",
        )
        print(f"Prepared {word_windows} word windows; fitted to {len(chunks)} chunks for {args.fit_model or 'no tokenizer'}")
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    print(f"Wrote {len(chunks)} chunks to {args.output}")


if __name__ == "__main__":
    main()
