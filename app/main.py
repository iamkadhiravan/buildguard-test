
from fastapi import FastAPI

app = FastAPI(
    title="BuildGuard AI",
    description="Autonomous AI Software Reliability Engineer",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "message": "BuildGuard AI is running!",
        "status": "healthy"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "BuildGuard Backend"
    }
