"""Embed transcribed lecture chunks with Ollama and save to embeddings.joblib."""
from pathlib import Path
import json
import joblib
import pandas as pd
import requests

EMBED_MODEL = 'bge-m3'  # Must match process_incoming.py
EMBED_URL = 'http://localhost:11434/api/embed'


def create_embedding(text):
    response = requests.post(EMBED_URL, json={'model': EMBED_MODEL, 'input': [text]}, timeout=120)
    response.raise_for_status()
    return response.json()['embeddings'][0]


def main():
    folder = Path('jsons')
    if not folder.is_dir():
        raise SystemExit('Missing jsons/ folder. Run create_chunks.py first.')
    records = []
    for path in sorted(folder.glob('*.json')):
        print(f'Processing {path.name}')
        with path.open(encoding='utf-8') as file:
            chunks = json.load(file)['chunks']
        for chunk in chunks:
            if not chunk.get('text', '').strip():
                continue
            item = dict(chunk)
            item['chunk_id'] = len(records)
            item['embedding'] = create_embedding(item['text'])
            records.append(item)
    if not records:
        raise SystemExit('No transcript chunks found. Nothing saved.')
    joblib.dump(pd.DataFrame(records), 'embeddings.joblib')
    print(f'Saved {len(records)} embeddings using {EMBED_MODEL} to embeddings.joblib')


if __name__ == '__main__':
    main()
