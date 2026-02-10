from fastapi import APIRouter
from ..models.schemas import ChatRequest, ChatResponse
from ..services.llm import LLMProvider
from ..services.memory import MemoryStore
from ..services.emotion import EmotionAnalyzer

router = APIRouter()

llm = LLMProvider()
memory = MemoryStore()
emotions = EmotionAnalyzer()

@router.post("/message", response_model=ChatResponse)
def send_message(payload: ChatRequest):
    # Analyze emotion from user text
    emo = emotions.analyze_text(payload.message)

    # Retrieve related memories
    context_memories = memory.search_related(payload.message, top_k=3)

    # Build system/context
    system = (
        "You are KD, an emotionally-aware companion."
        " Speak with warmth and care. Use short paragraphs."
        " If relevant, weave shared memories naturally."
    )

    response_text = llm.generate_reply(
        user_message=payload.message,
        system_prompt=system,
        context_memories=context_memories,
        user_emotion=emo,
    )

    # Store conversation with tags
    memory.add_memory(
        speaker="user",
        text=payload.message,
        tags={"emotion": emo.get("label"), "valence": emo.get("valence")},
    )
    memory.add_memory(
        speaker="kd",
        text=response_text,
        tags={"based_on": [m.get("id") for m in context_memories]},
    )

    return ChatResponse(reply=response_text, user_emotion=emo, used_memories=context_memories)
