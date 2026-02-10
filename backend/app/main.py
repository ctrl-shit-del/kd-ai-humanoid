from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .routes import chat, memory
from .services.scheduler import start_scheduler

app = FastAPI(title="KD Companion API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(memory.router, prefix="/memory", tags=["memory"])

@app.get("/health")
def health():
    return {"status": "ok"}

# Start background scheduler when app starts
@app.on_event("startup")
def on_startup():
    start_scheduler()
