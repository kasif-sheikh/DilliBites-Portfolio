# DilliBites - AI-Powered Food Discovery Platform

A full-stack food discovery application combining a Next.js frontend, Express backend, PostgreSQL database, and Python FastAPI AI service.

## Project Structure

- frontend/ - Next.js, React and TypeScript
- backend/ - Node.js, Express and Prisma
- ai-service/ - Python, FastAPI, ChromaDB and RAG
- postgres-setup/ - PostgreSQL configuration
- context/ - Project documentation

## Local Services

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend | http://localhost:4000 |
| AI Service | http://localhost:8000 |

## Setup

Install dependencies in each service directory and configure its environment file using the corresponding .env.example template.

### Backend

    cd backend
    npm install
    Copy-Item .env.example .env
    npm run db:generate
    npm run dev

### Frontend

    cd frontend
    npm install
    Copy-Item .env.example .env.local
    npm run dev

### AI Service

    cd ai-service
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -e .
    Copy-Item .env.example .env
    python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

## Features

- Food and vendor discovery
- Food listing search and filters
- Semantic search using embeddings
- AI-powered conversational food discovery with RAG
- PostgreSQL-backed application data

## Security

- Never commit real .env files, database passwords or API keys.
- Keep local ChromaDB data and generated files out of version control.
