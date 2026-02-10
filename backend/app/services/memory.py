import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
MEM_FILE = DATA_DIR / "memories.jsonl"
DATA_DIR.mkdir(parents=True, exist_ok=True)

class MemoryStore:
    def __init__(self):
        MEM_FILE.touch(exist_ok=True)

    def add_memory(self, speaker: str, text: str, tags: Dict[str, Any] | None = None) -> str:
        mid = str(uuid.uuid4())
        rec = {
            "id": mid,
            "ts": datetime.utcnow().isoformat(),
            "speaker": speaker,
            "text": text,
            "tags": tags or {},
        }
        with MEM_FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return mid

    def all(self) -> List[Dict[str, Any]]:
        items: List[Dict[str, Any]] = []
        if not MEM_FILE.exists():
            return items
        with MEM_FILE.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    items.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
        return items

    def search_related(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        # Very simple lexical scoring as a placeholder.
        q_terms = set(query.lower().split())
        scored = []
        for m in self.all():
            text = (m.get("text") or "").lower()
            score = sum(1 for t in q_terms if t in text)
            if score > 0:
                scored.append((score, m))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [m for _, m in scored[:top_k]]
