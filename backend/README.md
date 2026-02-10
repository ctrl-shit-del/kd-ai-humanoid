# KD Backend (FastAPI)

A minimal but extensible backend for KD, your emotionally-aware AI companion. Ships with:

- FastAPI app with chat, memory, and health endpoints
- File-backed memory store with emotion tags
- LLM provider abstraction (OpenAI optional)
- Nightly "dream engine" job that summarizes the day into logs

## Quickstart (Windows, PowerShell)

1. Create venv and install deps
```
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -U pip; pip install -e .
```

2. Run the server
```
uvicorn app.main:app --reload
```

3. Try it
```
Invoke-WebRequest http://127.0.0.1:8000/health
```

Optional providers: `pip install -e .[openai,vector]`
