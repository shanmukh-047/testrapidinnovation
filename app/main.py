from fastapi import FastAPI
from .routers import auth, search, image, dashboard

app = FastAPI(title="AI Content Explorer")

app.include_router(auth.router)
app.include_router(search.router)
app.include_router(image.router)
app.include_router(dashboard.router)

@app.get("/")
async def root():
    return {"msg": "AI Content Explorer API running"}