#!/usr/bin/env python3
"""
src/ingest.py — Document chunking, embedding, and indexing for Document Q&A (RAG).

Supports two backends:
  1. --backend hf    (default): Hugging Face ecosystem pipeline using
       - `datasets` to load local Markdown/text files
       - `transformers.AutoTokenizer` for exact token-aware chunking
       - `sentence-transformers` (`sentence-transformers/all-MiniLM-L6-v2` on HF Hub)
       - `faiss-cpu` (IndexFlatIP on L2-normalized vectors = cosine similarity)
  2. --backend tfidf : Lightweight zero-dependency offline baseline (for sandbox/CI tests)

Usage:
    python src/ingest.py --data_dir data --out_dir index --chunk_size 140 --overlap 25 --backend hf
    python src/ingest.py --data_dir data --out_dir index --chunk_size 140 --overlap 25 --backend tfidf
"""

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path


def load_markdown_corpus(data_dir: Path):
    docs = []
    for p in sorted(data_dir.glob("*.md")):
        docs.append({"source": p.name, "text": p.read_text(encoding="utf-8")})
    if not docs:
        raise FileNotFoundError(f"No .md documents found in {data_dir}")
    return docs


def chunk_by_words(docs, chunk_size: int, overlap: int):
    chunks = []
    step = max(1, chunk_size - overlap)
    for d in docs:
        words = d["text"].split()
        idx, cid = 0, 1
        while idx < len(words):
            window = words[idx:idx + chunk_size]
            chunks.append({
                "chunk_id": f"{d['source']}#c{cid:02d}",
                "source": d["source"],
                "text": " ".join(window),
                "unit_count": len(window),
            })
            if idx + chunk_size >= len(words):
                break
            idx += step
            cid += 1
    return chunks


def chunk_with_hf_tokenizer(docs, model_name: str, chunk_size: int, overlap: int):
    """Exact token-aware chunking using Hugging Face AutoTokenizer + datasets."""
    from datasets import Dataset
    from transformers import AutoTokenizer

    ds = Dataset.from_list(docs)
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    chunks = []
    step = max(1, chunk_size - overlap)
    for row in ds:
        token_ids = tokenizer.encode(row["text"], add_special_tokens=False)
        idx, cid = 0, 1
        while idx < len(token_ids):
            window_ids = token_ids[idx:idx + chunk_size]
            chunk_text = tokenizer.decode(window_ids, skip_special_tokens=True)
            chunks.append({
                "chunk_id": f"{row['source']}#c{cid:02d}",
                "source": row["source"],
                "text": chunk_text,
                "unit_count": len(window_ids),
            })
            if idx + chunk_size >= len(token_ids):
                break
            idx += step
            cid += 1
    return chunks


def build_hf_faiss_index(chunks, model_name: str, out_dir: Path):
    import faiss
    import numpy as np
    from sentence_transformers import SentenceTransformer

    print(f"[HF] Loading embedding model from Hugging Face Hub: {model_name}")
    model = SentenceTransformer(model_name)
    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
    embeddings = np.asarray(embeddings, dtype="float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])  # inner product on unit vectors = cosine
    index.add(embeddings)

    out_dir.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(out_dir / "vectors.faiss"))
    (out_dir / "chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    (out_dir / "meta.json").write_text(json.dumps({
        "backend": "hf",
        "model_name": model_name,
        "num_chunks": len(chunks),
        "dim": int(embeddings.shape[1]),
    }, indent=2), encoding="utf-8")
    print(f"[HF] Saved {len(chunks)} chunks & FAISS index to {out_dir}")


def tokenize(text: str):
    return [t for t in re.findall(r"[a-z0-9%.\-]+", text.lower()) if len(t) > 1]


def build_tfidf_index(chunks, out_dir: Path):
    doc_tokens = [tokenize(c["text"]) for c in chunks]
    n_docs = len(chunks)
    df = Counter()
    for toks in doc_tokens:
        for t in set(toks):
            df[t] += 1
    idf = {t: math.log((n_docs + 1) / (cnt + 1)) + 1.0 for t, cnt in df.items()}
    vecs = []
    for toks in doc_tokens:
        tf = Counter(toks)
        v = {t: (cnt / max(1, len(toks))) * idf[t] for t, cnt in tf.items()}
        norm = math.sqrt(sum(val * val for val in v.values())) or 1.0
        vecs.append({t: round(val / norm, 6) for t, val in v.items()})

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    (out_dir / "tfidf.json").write_text(json.dumps({"idf": idf, "vecs": vecs}), encoding="utf-8")
    (out_dir / "meta.json").write_text(json.dumps({
        "backend": "tfidf",
        "num_chunks": len(chunks),
    }, indent=2), encoding="utf-8")
    print(f"[TF-IDF] Saved {len(chunks)} chunks & offline index to {out_dir}")


def main():
    parser = argparse.ArgumentParser(description="Chunk, embed, and index documents for RAG.")
    parser.add_argument("--data_dir", type=Path, default=Path("data"))
    parser.add_argument("--out_dir", type=Path, default=Path("index"))
    parser.add_argument("--model", type=str, default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--chunk_size", type=int, default=140)
    parser.add_argument("--overlap", type=int, default=25)
    parser.add_argument("--backend", choices=["hf", "tfidf"], default="hf")
    args = parser.parse_args()

    docs = load_markdown_corpus(args.data_dir)
    if args.backend == "hf":
        chunks = chunk_with_hf_tokenizer(docs, args.model, args.chunk_size, args.overlap)
        build_hf_faiss_index(chunks, args.model, args.out_dir)
    else:
        chunks = chunk_by_words(docs, args.chunk_size, args.overlap)
        build_tfidf_index(chunks, args.out_dir)


if __name__ == "__main__":
    main()
