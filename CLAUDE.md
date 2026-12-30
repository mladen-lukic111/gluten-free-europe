# CLAUDE.md

Context and rules for AI coding assistants working in this repository.

## Project

**Gluten-free Europe** helps people with celiac disease find 100% gluten-free places in European cities.
Place data comes from OpenStreetMap (Overpass API) and is imported into our own database.

Planned AI features (not built yet):
- **Natural-language search**: "safe pizza in Vienna" → structured filters → SQL
- **Ask about a place**: RAG answers grounded in our data, with sources
- **Agent**: multi-step questions using tools (`search_places`, `get_nearby`)

## Stack

Target stack. Only the FastAPI backend exists so far.

| Layer | Tech |
| --- | --- |
| Backend | Python 3.12, FastAPI, Pydantic, SQLModel |
| Database | PostgreSQL + pgvector |
| Frontend | React + TypeScript (Vite), TanStack Query, React Router, Leaflet |
| AI | Claude API (Anthropic Python SDK), embeddings provider: see `docs/decisions.md` |
| Infra | Docker Compose, Caddy, Hetzner, GitHub Actions |

## Repository layout

```
backend/
  app/main.py        FastAPI app
  requirements.txt   pinned Python packages
docs/decisions.md    architecture decision log
```

## Commands

```bash
# Backend (from backend/, with .venv activated)
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Architecture rules

- The frontend never calls the LLM. All AI calls go through FastAPI, which holds the API key.
- Facts about places come from the database, never from model knowledge. The model returns filters or cites place IDs.
- Default filter is `gf_level = only`. Places with `gf_level = yes` are always clearly labeled.
- `(osm_type, osm_id)` is the unique key for imported places.
- Secrets live only in `.env`, which is never committed.
- Every AI feature has an eval in `backend/evals/`. Prompt or model changes are judged by eval results.

## Conventions

- Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `test:`)
- One feature per branch, merged to `main` through a pull request
- Python: type hints everywhere, Pydantic models for all API input and output
- TypeScript: strict mode, no `any`
- Non-trivial decisions are recorded in `docs/decisions.md` (what, alternatives, why)

## Working with Claude

This is a learning-focused portfolio project. The developer must be able to explain every line.

- Explain the approach before writing code.
- Core logic (data model, endpoints, prompts, RAG pipeline, agent loop, evals): give hints and review the developer's code instead of writing full solutions.
- Boilerplate (Docker, CI, configuration, styling) can be written directly.
- Keep changes small and reviewable. No unused code and no comments that restate the code.
- When a change touches an AI feature, add or update its eval.
- When a new folder or command is added, update this file in the same pull request.
