from fastapi import APIRouter

router = APIRouter(prefix="/search", tags=["search"])

@router.post("/")
async def run_search(q: str):
    return {"query": q, "results": "stubbed search"}