# MuseGen – Prompt-to-Music in 4 Seconds

> Built for venues who need "right music, right time" — the same problem finetunes is solving across APAC.

**Live demo:** https://app.musegenx1000.com  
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
