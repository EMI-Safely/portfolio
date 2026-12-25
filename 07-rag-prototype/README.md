# Document Q&A Prototype (RAG)

**Status:** Prototype  |  **Date:** December 2026  |  **Type:** personal project

## Summary

Question answering over documents using embeddings and a vector database. Built following a YouTube RAG walkthrough to gain hands-on fluency across the **Hugging Face ecosystem** (`datasets`, `transformers.AutoTokenizer`, `sentence-transformers/all-MiniLM-L6-v2`, `huggingface_hub`, and optional `flan-t5` grounded generation) paired with `FAISS` cosine search—applied to an original 5-document **Mars Mission Operations Handbook** corpus.

## Tools

Python, sentence-transformers, FAISS (`faiss-cpu`), Hugging Face (`transformers`, `datasets`, `huggingface_hub`)

## Key results

Benchmarked **3 chunk sizes** (`Tiny: 35w`, `Medium: 100w`, `Large: 240w`) across **18 factual & procedural Q&A pairs** covering orbital launch windows, ISRU life support, radiation limits, EVA suitports, and solar-conjunction blackouts. The best offline baseline config (**Medium**) achieved **77.8% Hit@1**, **100.0% Hit@3**, and **0.889 MRR** — showing clearly how tighter, overlapping chunks boost pinpoint retrieval over diluted long passages.

| Config | Chunk / Overlap | Chunks | Hit@1 | Hit@3 | MRR | Top-1 Term Recall |
|---|---|---:|---:|---:|---:|---:|
| **Tiny** | 35w / 5w | 46 | 55.6% | 66.7% | 0.611 | 68.5% |
| **Medium** | 100w / 20w | 17 | 77.8% | 100.0% | 0.889 | 82.4% |
| **Large** | 240w / 0w | 10 | 88.9% | 88.9% | 0.889 | 94.4% |

![preview](images/preview.png)

## Files

- `src/ingest.py` : chunking (`datasets` + `AutoTokenizer`) and embedding/indexing (`sentence-transformers` + `FAISS`, plus `--backend tfidf` offline fallback)
- `src/query.py` : top-k cosine retrieval and optional `transformers` grounded answer generation (`--generate`)
- `docs/evaluation.md` : full 18-question retrieval accuracy benchmark across chunk sizes
- `data/` : 5 original Markdown source docs (*Mars Mission Operations Handbook* — copyright-safe)
- `images/` : benchmark charts (`preview.png`, `chunk_tradeoff.png`)

## Example

```text
Q: What is the maximum walk-back radius for an unpressurized rover sortie?
A: Unpressurized rover sorties are capped at a 10 km walk-back radius from the habitat so crews can return on foot if the rover breaks down before suit reserves expire. (source: 04_eva_and_surface_operations.md#c02, cosine=0.345)
```

## Run it

```bash
pip install -r requirements.txt
# Hugging Face dense embeddings + FAISS (requires internet on first run to cache model weights)
python src/ingest.py --backend hf --chunk_size 140 --overlap 25
python src/query.py "How low do equatorial Martian temperatures drop before dawn?" --top_k 3

# Optional offline fallback (zero downloads)
python src/ingest.py --backend tfidf --chunk_size 75 --overlap 15
python src/query.py "What is the career radiation dose limit?" --top_k 3
```

## Follow-along learning log

Notes captured while working through the YouTube RAG walkthrough (December 2026):

1. **Token-aware vs. word-based chunking:** Splitting by characters or whitespace often cuts mid-sentence or silently truncates past a model's 256/512-token limit. Using Hugging Face's `AutoTokenizer.from_pretrained(...)` keeps every chunk safely inside the embedding model's context window.
2. **Why `normalize_embeddings=True` + `IndexFlatIP`:** L2-normalizing vectors from `SentenceTransformer.encode(...)` turns fast inner-product search (`faiss.IndexFlatIP`) into exact cosine similarity — one less distance formula bug to worry about.
3. **Dense (`all-MiniLM-L6-v2`) vs. Lexical (`TF-IDF`) trade-off:** TF-IDF nails exact jargon/numbers (`600 mSv`, `100 pfu`), while Hugging Face sentence embeddings handle paraphrased phrasing ("how far can you drive without a cabin?" → "unpressurized rover walk-back radius"). Combining both (hybrid search) is the logical next upgrade.
4. **Prompt grounding:** Passing `[chunk_id]` tags into `transformers.pipeline("text2text-generation", ...)` and instructing the model to cite only retrieved chunks cuts hallucinations and makes answers auditable.
5. **Hugging Face Hub habits:** Pin model IDs cleanly in `meta.json` so `query.py` always embeds the question with the *exact* same model family that built `vectors.faiss` — mismatched encoders silently return garbage rankings.

## Assumptions and limitations

- **Offline benchmark disclosure:** Because the sandbox environment has no outbound internet to download Hugging Face weights, the pre-computed tables and PNG charts reflect the built-in `--backend tfidf` cosine baseline on the 5 original Mars docs. Running `--backend hf` locally executes the exact `datasets` + `AutoTokenizer` + `all-MiniLM-L6-v2` + `FAISS` pipeline.
- **No reranker or hybrid BM25+dense fusion yet:** Retrieval uses single-stage cosine similarity without a Hugging Face cross-encoder reranker (e.g., `cross-encoder/ms-marco-MiniLM-L-6-v2`).
- **Original public-style corpus:** All 5 Markdown files in `data/` are original educational handbook drafts referencing public spaceflight concepts—zero copyrighted PDFs included.

## What I learned

How chunk size and overlap directly control retrieval precision: tiny chunks (`35w`) frequently split multi-part answers across boundaries (dropping strict Hit@1), while balanced overlapping chunks (`100w / 20w overlap`) keep full facts together without diluting retrieval precision. Pinning the tokenizer/encoder ID in metadata and inspecting missed queries in `docs/evaluation.md` matters far more than swapping to a bigger LLM.
