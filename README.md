# AI Health Assistant

A wellness-focused application with a React/Vite frontend and FastAPI backend. The backend offers a health check, a chat endpoint, specialist routing, urgent-symptom escalation, and an optional retrieval QA endpoint. It is not a substitute for professional medical advice, diagnosis, or treatment.

## Repository structure

- `backend/app/` — FastAPI API, assistant routing, LLM integration, and QA endpoint
- `backend/tests/` — API and routing tests
- `frontend/` — React/Vite user interface
- `docs/`, `alembic/`, `scripts/`, `infra/` — project documentation, migrations, tooling, and infrastructure

`AI-Health-Assistant` is the canonical project repository. The separate `backend` and `frontend` repositories are upstream source projects; changes should be made here unless you intentionally maintain a sync workflow.

## Run locally

Requirements: Python 3.11+, Node.js 20+, and npm.

1. Copy `.env.example` to `.env` and set `OPENAI_API_KEY` if you want live model responses. Without a key, the backend uses its local fallback behavior.
2. Start the API:

   ```bash
   cd backend
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell: .venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

3. In a second terminal, start the UI:

   ```bash
   cd frontend
   npm ci
   npm run dev
   ```

4. Open `http://localhost:5173`. The UI calls `http://localhost:8000`; set `VITE_API_BASE_URL` in `frontend/.env` to override it. The API accepts local Vite origins through `CORS_ORIGINS`.

## Run with Docker Compose

From the repository root, copy `.env.example` to `.env`, optionally configure `OPENAI_API_KEY`, then run:

```bash
docker compose up --build
```

Open `http://localhost:5173`; the API health check is at `http://localhost:8000/health`.

## Validate changes

```bash
# Backend tests
cd backend
python -m pytest -q

# Frontend production build
cd ../frontend
npm ci
npm run build
```

## API contract

`POST /chat` accepts `message`, optional `goals`, `context`, `user_profile`, and `selected_agent`. The response contains `reply`, `model`, `active_agent`, and `safety_warning`. Emergency symptom guidance takes precedence over specialist selection and LLM responses.

Do not commit `.env` files, API keys, patient data, generated caches, or compiled Python files. Use `.env.example` as the safe configuration template.
