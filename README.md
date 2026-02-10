# 🤖 KD - Emotionally-Aware AI Humanoid

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![ROS2](https://img.shields.io/badge/ROS2-Humble-blue.svg)](https://docs.ros.org/)
[![Unity](https://img.shields.io/badge/Unity-2022.x-black.svg)](https://unity.com/)

## 📋 Overview

**KD** is an emotionally-aware AI humanoid platform that combines advanced natural language processing, memory systems, and robotic embodiment. The project aims to create a companion robot that can understand context, remember conversations, and interact naturally with humans.

### 🎯 Key Features

- **🧠 Conversational AI**: Natural language understanding with Ollama/OpenAI integration
- **💭 Memory System**: Long-term conversation memory and context retention
- **🎤 Voice Interaction**: Speech recognition and text-to-speech capabilities
- **🤖 ROS2 Integration**: Robot control and sensor management
- **🎮 Unity Interface**: 3D visualization and animation
- **📱 Messaging Integration**: Future WhatsApp/Telegram clone for remote interaction
- **💫 Dream Engine**: Background processing and knowledge consolidation

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│      Unity Frontend (UI/3D)        │
└───────────────┬─────────────────────┘
                │ WebSocket
┌───────────────▼─────────────────────┐
│   FastAPI Backend (Python)          │
│   • Memory Management               │
│   • LLM Integration (OpenAI/Ollama) │
│   • Dream Engine                    │
│   • Emotion Processing              │
└───────────────┬─────────────────────┘
                │ ROS2 Bridge
┌───────────────▼─────────────────────┐
│   ROS2 Layer (Robot Control)        │
│   • Motor Control                   │
│   • Sensor Processing               │
│   • Navigation                      │
└─────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Ollama (for local LLM) or OpenAI API key
- Node.js (for Unity WebSocket server)
- ROS2 Humble (optional, for robotics features)

### Backend Setup (FastAPI)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -U pip
pip install -e .

# Optional extras (OpenAI + Vector DB)
pip install -e .[openai,vector]

# Create .env file
# Add your API keys
```

**Environment variables** (create `.env` in `backend/`):
- OPENAI_API_KEY=sk-...
- OPENAI_MODEL=gpt-4o-mini

**Run the server:**
```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## 📁 Project Structure

```
GGs/
├── backend/              # FastAPI backend application
│   ├── app/
│   │   ├── main.py      # Main FastAPI app
│   │   ├── memory/      # Memory management system
│   │   ├── llm/         # LLM integration stubs
│   │   └── dream/       # Dream engine
│   ├── pyproject.toml   # Python dependencies
│   └── .env             # Environment variables
├── unity/               # Unity 3D interface (placeholder)
├── ros2/                # ROS2 robot control (placeholder)
├── messaging/           # Future messaging app
└── docs/                # Specs and design notes
```

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Ollama**: Local LLM inference (optional)
- **OpenAI API**: LLM provider
- **SQLite/PostgreSQL**: Conversation storage
- **Vector DB**: Semantic memory search

### Frontend (Planned)
- **Unity**: 3D character visualization
- **React**: Web dashboard
- **WebSocket**: Real-time communication

### Robotics (Planned)
- **ROS2**: Robot Operating System
- **Python**: Hardware control scripts

## 🧠 Key Components

### 1. Memory System
- Short-term conversation context
- Long-term historical conversations
- Semantic search for relevant memories

### 2. LLM Integration
- OpenAI GPT models
- Ollama for local inference

### 3. Dream Engine
- Background processing of memories
- Knowledge consolidation

## 📊 API Documentation

Once the server is running, visit:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 🚧 Roadmap

- [x] Basic FastAPI backend structure
- [x] LLM integration stubs
- [x] Memory system framework
- [ ] Unity 3D integration
- [ ] ROS2 robot control
- [ ] Voice interaction
- [ ] Messaging app
- [ ] Emotion recognition

## 📝 License

MIT License - See LICENSE file for details

---

**Building emotionally intelligent robots** 🤖💬
