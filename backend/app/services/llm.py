import os
from typing import List, Dict, Any

try:
    from openai import OpenAI  # type: ignore
except Exception:  # pragma: no cover
    OpenAI = None  # type: ignore

class LLMProvider:
    def __init__(self):
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.client = None
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key and OpenAI is not None:
            try:
                self.client = OpenAI(api_key=api_key)
            except Exception:
                self.client = None

    def generate_reply(
        self,
        user_message: str,
        system_prompt: str,
        context_memories: List[Dict[str, Any]] | None = None,
        user_emotion: Dict[str, Any] | None = None,
    ) -> str:
        context_text = "\n".join([f"- {m.get('speaker')}: {m.get('text')}" for m in (context_memories or [])])
        system = system_prompt + "\nContext memories:\n" + (context_text or "(none)")
        mood = f"User emotion: {user_emotion}" if user_emotion else ""

        # Fallback local response if no API
        if self.client is None:
            return (
                f"I hear you. {mood}\n"
                f"You said: '{user_message}'. I’m here with you."
                f" Let's take a breath together."
            )

        try:
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.7,
            )
            return resp.choices[0].message.content or ""
        except Exception:
            return (
                "I’m having a little trouble thinking right now, but I’m here."
                " Tell me more so I can understand you better."
            )
