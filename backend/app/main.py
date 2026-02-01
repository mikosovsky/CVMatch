from fastapi import FastAPI
from backend.app.api.routes import router

app = FastAPI()

app.include_router(router, prefix="/v1/api")


@app.get("/health")
async def health_check():
    return {"status": "ok"}
