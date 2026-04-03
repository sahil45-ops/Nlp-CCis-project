# NLP Customer Complaint Analysis System

Phase 1 project setup for a GSD workflow implementation.

## Project Structure

```text
nlp-complaint-analyzer/
├── backend/
├── frontend/
├── ml/
├── requirements.txt
└── README.md
```

## Backend Setup (FastAPI)

```powershell
cd backend
..\.venv\Scripts\python.exe -m pip install -r ..\requirements.txt
..\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Health check: `GET http://127.0.0.1:8000/health`

## Frontend Setup (React + Vite + Tailwind)

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

## Current Scope

- Phase 1 only (setup and verification)
- No feature implementation yet
