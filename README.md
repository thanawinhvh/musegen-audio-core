# MuseGen – Prompt-to-Music in 4 Seconds

> Built for venues who need "right music, right time" — the same problem finetunes is solving across APAC.

**Live demo:** (add your video/gif here)  
**Stack:** Python 3.11, FastAPI, CLAP, Qdrant, librosa, Next.js

## Why this matches finetunes

- **Curation engine:** Text brief → CLAP embedding → hybrid vector search (metadata + audio) → rank by energy/BPM/key
- **Catalog ingestion:** `audio_ingest.py` extracts spectral features and embeddings, upserts to pgvector/Qdrant in one pass
- **Feedback flywheel:** Play/skip events logged to Supabase, nightly re-ranking job updates per-venue weights

## Quick start

```bash
pip install -r requirements.txt
python audio_ingest.py --input ./tracks
uvicorn api:app --reload
```

## Example brief
Input: "sporty rock café with burnt-orange walls, 4pm Bangkok"
Output: 30s loop, BPM 118, energy 0.71, key Am — generated in 4.2s

## Code samples for finetunes
1. `audio_ingest.py` – feature extraction + CLAP embedding
2. `api/routers/search.py` – hybrid retrieval
3. `dashboard/` – Next.js venue dashboard (live at pos.aroix1000.net)

Built by Thanawin — Bangkok-based AI engineer, builder of AIB AI POS.
