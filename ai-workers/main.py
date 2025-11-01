from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"status": "ok", "service": "ai-workers"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
