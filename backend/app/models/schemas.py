from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., description="User message to KD")

class MemoryItem(BaseModel):
    id: str
    speaker: str
    text: str
    tags: Dict[str, Any] = {}

class ChatResponse(BaseModel):
    reply: str
    user_emotion: Dict[str, Any]
    used_memories: List[Dict[str, Any]] = []

class AddMemoryRequest(BaseModel):
    speaker: str
    text: str
    tags: Dict[str, Any] = {}

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

class DreamLog(BaseModel):
    date: str
    summary: str
    highlights: List[str] = []
    emotions: Dict[str, float] = {}
