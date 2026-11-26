#!/usr/bin/env python3
from pathlib import Path

import requests

# checks the health endpoint and presence of data/faiss.index
BASE = 'http://localhost:8000'

def check_health():
    try:
        r = requests.get(f'{BASE}/health', timeout=5)
        print('health', r.status_code, r.text)
    except Exception as e:
        print('health check failed', e)
        raise

def check_index():
    p = Path('data/faiss.index')
    if not p.exists():
        raise SystemExit('faiss.index not found')
    print('faiss index found')

if __name__ == '__main__':
    check_health()
    check_index()
    print('smoke checks passed')
