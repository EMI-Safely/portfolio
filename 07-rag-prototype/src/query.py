#!/usr/bin/env python3
"""
src/query.py — Retrieve top-k relevant chunks (and optionally generate grounded answers
with a Hugging Face `transformers` text2text/causal pipeline).

Usage:
    python src/query.py "How low do equatorial Martian temperatures drop?" --top_k 3
    python src/query.py "What is the rover walk-back radius?" --generate google/flan-t5-small
"""

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path


def tokenize(text: str):
    return [t for t in re.findall(r"[a-z0-9%.\-]+", text.lower()) if len(t) > 1]


def retrieve_hf(query: str, index_dir: Path, meta: dict, top_k: int):
    import faiss
    import numpy as np
    from sentence_transformers import SentenceTransformer

    chunks = json.loads((index_dir / "chunks.json").read_text(encoding="utf-8"))
    index = faiss.read_index(str(index_dir / "vectors.faiss"))
    model = SentenceTransformer(meta["model_name"])
    q_vec = np.asarray(model.encode([query], normalize_embeddings=True), dtype="float32")
    scores, ids = index.search(q_vec, top_k)
    return [(float(sc), chunks[int(i)]) for sc, i in zip(scores[0], ids[0]) if i >= 0]


def retrieve_tfidf(query: str, index_dir: Path, top_k: int):
    chunks = json.loads((index_dir / "chunks.json").read_text(encoding="utf-8"))
    data = json.loads((index_dir / "tfidf.json").read_text(encoding="utf-8"))
    idf, vecs = data["idf"], data["vecs"]
    q_toks = tokenize(query)
    tf = Counter(q_toks)
    qv = {t: (cnt / max(1, len(q_toks))) * idf.get(t, 0.0) for t, cnt in tf.items() if t in idf}
    qnorm = math.sqrt(sum(v * v for v in qv.values())) or 1.0
    qv = {t: v / qnorm for t, v in qv.items()}
    scored = [(sum(v * cv.get(t, 0.0) for t, v in qv.items()), c) for c, cv in zip(chunks, vecs)]
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


def generate_grounded_answer(query: str, hits, gen_model: str):
    """Optional local Hugging Face transformers generation over retrieved context."""
    from transformers import pipeline

    context = "\n\n".join([f"[{c['chunk_id']}] {c['text']}" for _, c in hits])
    prompt = (
        "Answer the question using ONLY the context below. Cite the chunk ID in brackets.\n\n"
        f"Context:\n{context}\n\nQuestion: {query}\nAnswer:"
    )
    gen = pipeline("text2text-generation", model=gen_model, max_new_tokens=160)
    return gen(prompt)[0]["generated_text"]


def main():
    parser = argparse.ArgumentParser(description="Query the RAG document index.")
    parser.add_argument("question", type=str, help="Natural-language question")
    parser.add_argument("--index_dir", type=Path, default=Path("index"))
    parser.add_argument("--top_k", type=int, default=3)
    parser.add_argument("--generate", type=str, default=None, help="Optional HF model for synthesis (e.g. google/flan-t5-small)")
    args = parser.parse_args()

    meta = json.loads((args.index_dir / "meta.json").read_text(encoding="utf-8"))
    if meta["backend"] == "hf":
        hits = retrieve_hf(args.question, args.index_dir, meta, args.top_k)
    else:
        hits = retrieve_tfidf(args.question, args.index_dir, args.top_k)

    print(f"Q: {args.question}\n")
    for rank, (score, chunk) in enumerate(hits, start=1):
        print(f"[{rank}] {chunk['chunk_id']} (cosine={score:.3f})")
        print(f"    {chunk['text'][:240].strip()}...\n")

    if args.generate:
        print("Grounded Answer (HF transformers):")
        print(generate_grounded_answer(args.question, hits, args.generate))


if __name__ == "__main__":
    main()
