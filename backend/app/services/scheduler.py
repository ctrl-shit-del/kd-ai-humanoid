import threading
import schedule
import time
from datetime import datetime, timedelta
from pathlib import Path
from .memory import MemoryStore

LOG_DIR = Path(__file__).resolve().parents[2] / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

class DreamEngine:
    def __init__(self):
        self.memory = MemoryStore()

    def nightly(self):
        # Summarize last 24h interactions into a 'dream log'
        since = datetime.utcnow() - timedelta(hours=24)
        items = [m for m in self.memory.all() if m.get("ts") >= since.isoformat()]
        user_lines = [m.get("text", "") for m in items if m.get("speaker") == "user"]
        kd_lines = [m.get("text", "") for m in items if m.get("speaker") == "kd"]
        summary = (
            f"Dreaming about our last day... You shared {len(user_lines)} moments,"
            f" and I responded {len(kd_lines)} times."
        )
        path = LOG_DIR / f"dream_{datetime.utcnow().date()}.txt"
        with path.open("a", encoding="utf-8") as f:
            f.write(f"[{datetime.utcnow().isoformat()}]\n{summary}\n\n")

_dream = DreamEngine()


def _run_scheduler():
    # Run nightly at 02:00 UTC
    schedule.every().day.at("02:00").do(_dream.nightly)
    while True:
        schedule.run_pending()
        time.sleep(1)


def start_scheduler():
    t = threading.Thread(target=_run_scheduler, daemon=True)
    t.start()
