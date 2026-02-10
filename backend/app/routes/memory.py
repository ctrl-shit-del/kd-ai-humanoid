from fastapi import APIRouter
from ..models.schemas import AddMemoryRequest, SearchRequest, MemoryItem
from ..services.memory import MemoryStore

router = APIRouter()
mem = MemoryStore()

@router.post("/add")
def add_memory(req: AddMemoryRequest):
    mid = mem.add_memory(req.speaker, req.text, req.tags)
    return {"id": mid}

@router.post("/search")
def search(req: SearchRequest):
    return mem.search_related(req.query, req.top_k)

@router.get("/all")
def all_memories():
    return mem.all()
