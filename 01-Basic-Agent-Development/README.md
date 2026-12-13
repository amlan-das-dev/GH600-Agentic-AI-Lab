# Basic Agent Development

This exercise provides a small FastAPI application with health-check and
version endpoints.

## Structure

```text
01-Basic-Agent-Development/
├── README.md
├── app/
│   ├── __init__.py
│   └── main.py
└── tests/
    └── test_health.py
```

The virtual environment and dependency list are shared across exercises and live
in the repository root.

## Setup

From the repository root, create and activate the shared virtual environment
and install the dependencies (Windows PowerShell):

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For subsequent exercises, reuse `.venv` and add dependencies to the root
`requirements.txt` only when needed.

## Run

With the shared environment active, from the repository root:

```powershell
Set-Location .\01-Basic-Agent-Development
python -m uvicorn app.main:app
```

Request `GET http://127.0.0.1:8000/health` to receive HTTP 200 and:

```json
{
  "status": "healthy",
  "application": "GH600 Agentic AI Lab"
}
```

Request `GET http://127.0.0.1:8000/version` to receive HTTP 200 and:

```json
{
  "application": "GH600 Agentic AI Lab",
  "version": "1.0"
}
```

## Test

With the shared environment active, from the exercise folder:

```powershell
python -m pytest tests
```
