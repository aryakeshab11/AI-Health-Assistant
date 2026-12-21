#!/usr/bin/env python3
from pathlib import Path
import requests

# checks the health endpoint and presence of data.
BASE = os.getenv("BASE_URL","http://localhost:8000")

def check_health():
    try:
        r = requests.get(f'{BASE}/health', timeout=5)
        print('health', r.status_code, r.text)
    except Exception as e:
        print('health check failed', e)
        raise

def check_index():
    p = Path('data')
    if not p.exists():
        raise SystemExit('index not found')
    print('index found')

if __name__ == '__main__':
    check_health()
    check_index()
    print('checks passed')
