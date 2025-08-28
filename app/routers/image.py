from fastapi import APIRouter

router = APIRouter(prefix="/image", tags=["image"])

@router.post("/generate")
async def generate(prompt: str):
    return {"prompt": prompt, "image_url": "stubbed_url"}