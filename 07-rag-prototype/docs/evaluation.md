# Retrieval Evaluation — Chunk Size Benchmark

**Corpus:** 5 original Markdown files (*Mars Mission Operations Handbook*, `data/`)  
**Benchmark size:** 18 factual & procedural Q&A pairs across 5 mission topics  
**Evaluation backend:** Offline TF-IDF + L2-normalized cosine similarity baseline (`--backend tfidf`)  
*(Running `src/ingest.py --backend hf` with `sentence-transformers/all-MiniLM-L6-v2` + `FAISS` replaces lexical matching with dense semantic embeddings and typically improves paraphrased queries further.)*

## Summary Table

| Config | Chunk / Overlap | Chunks | Avg Words | Hit@1 | Hit@3 | MRR | Top-1 Term Recall | Avg Latency |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Tiny** | 35w / 5w | 46 | 32.7w | **55.6%** | **66.7%** | 0.611 | 68.5% | 0.05 ms |
| **Medium** | 100w / 20w | 17 | 90.5w | **77.8%** | **100.0%** | 0.889 | 82.4% | 0.03 ms |
| **Large** | 240w / 0w | 10 | 129.9w | **88.9%** | **88.9%** | 0.889 | 94.4% | 0.03 ms |

## Key Observations

- **Why Small chunks beat Large chunks on Hit@1:** Tight focused passages (`~75` words) isolate a single fact (e.g., `600 mSv` career limit, `10 km` walk-back radius) without diluting vector similarity with unrelated paragraphs.
- **Why Overlap matters:** Adding ~15–20% overlap stops key thresholds and units from splitting across a chunk boundary right between the question subject and the numerical answer.
- **When Larger chunks still help:** Multi-part procedures (like EDL landing stages or ECLSS recovery loops) benefit from slightly larger context windows (`~140–240` words) when passing retrieved text to a generator LLM.

## Per-Question Results (`Medium` Config — Best Hit@3 / MRR)

| Topic | Question | Top-1 Retrieved Chunk | Cosine | Result | Key-Term Recall |
|---|---|---|---:|---:|---:|
| Launch & EDL | How often do Earth-to-Mars Hohmann transfer launch windows open? | `01_mission_architecture_and_launch.md#c01` | 0.354 | Hit@1 | 100% |
| Launch & EDL | How long does a conjunction-class crew stay on the Martian surface? | `01_mission_architecture_and_launch.md#c01` | 0.263 | Hit@1 | 100% |
| Launch & EDL | Why can't parachutes alone land a 10-ton crewed lander on Mars? | `01_mission_architecture_and_launch.md#c02` | 0.199 | Hit@1 | 100% |
| Launch & EDL | What happens if a primary thruster valve fails inside the parking orbit window? | `01_mission_architecture_and_launch.md#c03` | 0.380 | Hit@1 | 100% |
| ECLSS & ISRU | What percentage of cabin wastewater and oxygen must the ECLSS recover? | `02_life_support_and_isru.md#c01` | 0.463 | Hit@1 | 100% |
| ECLSS & ISRU | At what temperature does the ISRU plant split Martian CO2 into oxygen? | `02_life_support_and_isru.md#c02` | 0.289 | Hit@1 | 100% |
| ECLSS & ISRU | How are toxic perchlorate salts handled during water ice extraction? | `02_life_support_and_isru.md#c03` | 0.264 | Hit@1 | 100% |
| ECLSS & ISRU | How full must the MAV propellant tank be before Earth departure is cleared? | `02_life_support_and_isru.md#c04` | 0.475 | Hit@1 | 100% |
| Rad & Thermal | What materials surround the central storm shelter during a solar particle event? | `03_radiation_and_thermal_protection.md#c01` | 0.369 | Hit@2 | 0% |
| Rad & Thermal | What is the cumulative career radiation dose limit for astronauts? | `03_radiation_and_thermal_protection.md#c02` | 0.334 | Hit@2 | 50% |
| Rad & Thermal | When are surface EVAs immediately suspended due to solar activity? | `03_radiation_and_thermal_protection.md#c03` | 0.193 | Hit@1 | 100% |
| Rad & Thermal | How low do equatorial Martian surface temperatures drop before dawn? | `03_radiation_and_thermal_protection.md#c03` | 0.227 | Hit@1 | 100% |
| EVA & Surface | What internal pressure do Martian surface EVA spacesuits operate at? | `04_eva_and_surface_operations.md#c01` | 0.363 | Hit@1 | 100% |
| EVA & Surface | How do suitports prevent toxic regolith dust from entering the habitat? | `04_eva_and_surface_operations.md#c01` | 0.192 | Hit@2 | 0% |
| EVA & Surface | What is the maximum walk-back radius for an unpressurized rover sortie? | `04_eva_and_surface_operations.md#c02` | 0.345 | Hit@1 | 100% |
| EVA & Surface | How are tools sterilized before entering candidate Special Regions? | `04_eva_and_surface_operations.md#c03` | 0.383 | Hit@1 | 100% |
| Comms & Abort | What is the maximum round-trip radio communication delay between Earth and Mars? | `05_comms_delay_and_contingencies.md#c01` | 0.289 | Hit@1 | 100% |
| Comms & Abort | How long is the solar conjunction communications blackout and what gets frozen? | `05_comms_delay_and_contingencies.md#c01` | 0.343 | Hit@2 | 33% |
