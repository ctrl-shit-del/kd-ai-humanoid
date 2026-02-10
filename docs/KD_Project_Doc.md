# KD: An Emotionally-Aware AI Humanoid Companion

This document is your working spec and roadmap. It mirrors your vision and breaks it into shippable milestones you can run locally.

## Vision
KD is not a chatbot; she is a presence. She listens, remembers, and grows alongside you. The stack blends Unity (avatar + gestures) with a ROS2/Gazebo robot base, a FastAPI brain with memory and LLMs, and a nightly dream engine.

## Architecture Overview
- Unity 3D avatar (ReadyPlayerMe/Blender import) with eye contact, micro-gestures
- FastAPI backend (this repo) for chat, memory, emotion analysis, dream engine
- Memory store: JSONL now; ChromaDB/Pinecone later for vector recall
- LLM: OpenAI GPT models via provider abstraction; local fallbacks
- Voice: Whisper STT (future), ElevenLabs TTS (future)
- Messaging bridge: FastAPI + future WhatsApp/Telegram clone
- Optional wearables: HR, GPS via IoT bridge

## Modules and Status
1) KD Avatar (Unity) — planned
2) NovaGPT Layer — stubbed via `services/llm.py`
3) Emotion Listener — basic sentiment via TextBlob
4) Messaging Personality — FastAPI endpoints `/chat`, `/memory`
5) Memory Embeddings — lexical stub now; vector adapters planned
6) Micro-Gestures — to be triggered by backend signals later
7) Dream Engine — nightly file logs in `logs/`
8) Sleep & Mood — to be added (time-of-day state machine)
9) Real-World Integration — ROS2 and wearable bridges later

## API Sketch
- GET /health
- POST /chat/message { message }
- POST /memory/add { speaker, text, tags }
- POST /memory/search { query, top_k }
- GET /memory/all

## Data
- `data/memories.jsonl` — append-only memory log with tags
- `logs/dream_YYYY-MM-DD.txt` — dream summaries

## Roadmap (Milestones)
- M0: Backend skeleton (this) — DONE
- M1: CLI smoke tests and Windows scripts — NEXT
- M2: Vector DB adapter (ChromaDB) + embeddings
- M3: STT/TTS integration + tone modulation hooks
- M4: Unity hooks: WebSocket or HTTP signals for gestures
- M5: Messaging bridge service + persona templates
- M6: Sleep & mood finite state machine
- M7: ROS2 topic bridge for physical robot

## Security & Privacy Notes
- Keep `.env` out of VCS; store API keys locally
- Memory log contains personal content — encrypt-at-rest later
- Provide an “erase memory” endpoint and redaction tools later

## Acceptance Criteria for M0-M1
- `uvicorn app.main:app --reload` starts
- /health returns {status: ok}
- /chat/message returns empathetic fallback without OpenAI key
- /memory/add + /memory/search work and write to `data/`
