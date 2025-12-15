\# AI-Ready REST API



\## Description

This is an async REST API built with FastAPI, ready for AI model integration. 

It provides endpoints to check system health, summarize text, and track request statistics.



\## Features

\- Async endpoints with proper error handling

\- JSON input/output

\- Logging for all endpoints

\- Request counting (/stats)

\- Health check (/health)



\## Endpoints

\- `GET /` → API status

\- `GET /health` → Health check

\- `POST /summarize` → Accepts JSON `{"text": "..."}` and returns a summary

\- `GET /stats` → Returns total summarize requests count



\## Tech Stack

\- Python 3.11+

\- FastAPI

\- Pydantic

\- Uvicorn

\- Git / GitHub



\## Run Locally

```bash

\# Create virtual environment

python -m venv venv

\# Activate venv

.\\venv\\Scripts\\activate  # Windows

source venv/bin/activate  # Mac/Linux

\# Install dependencies

pip install -r requirements.txt

\# Start server

uvicorn app.main:app --reload



