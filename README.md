
# Alcovia Assistant Tool Layer

Backend tool layer for the Alcovia SDE Intern take-home assignment (AI Agents & Internal Systems).

## Tech Stack
- Python 3.11
- FastAPI
- Pydantic
- JSON-based data storage

## Project Structure
- `app/` — API endpoints, authorization, schemas and data access
- `data/` — Assignment datasets
- `tests/` — Test cases
- `requirements.txt` — Python dependencies

## Run Locally

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

API documentation: `http://127.0.0.1:8000/docs`

## Assignment
Alcovia SDE Intern — AI Agents & Internal Systems.
