# audio_ingest.py – minimal prototype for finetunes
import librosa
import numpy as np
import torch
from transformers import ClapModel, ClapProcessor
import psycopg2

processor = ClapProcessor.from_pretrained("laion/clap-htsat-unfused")
model = ClapModel.from_pretrained("laion/clap-htsat-unfused")

def extract_features(path):
    y, sr = librosa.load(path, sr=22050, duration=30)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr).mean()
    energy = np.mean(librosa.feature.rms(y=y))
    key = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][int(chroma*12)%12]
    return {"bpm": float(tempo), "key": key, "energy": float(energy)}

def get_embedding(path):
    y, sr = librosa.load(path, sr=48000, duration=10)
    inputs = processor(audios=y, sampling_rate=sr, return_tensors="pt")
    with torch.no_grad():
        emb = model.get_audio_features(**inputs)
    return emb[0].tolist()

def ingest(path):
    meta = extract_features(path)
    emb = get_embedding(path)
    # upsert to pgvector (example)
    # conn = psycopg2.connect(...)
    # cursor.execute("INSERT INTO tracks (path,bpm,key,energy,embedding) VALUES (%s,%s,%s,%s,%s)", (path, meta['bpm'], meta['key'], meta['energy'], emb))
    print(f"Ingested {path}: {meta['bpm']:.0f} BPM, {meta['key']}, energy {meta['energy']:.2f}")

if __name__ == "__main__":
    ingest("sample.wav")
