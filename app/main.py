from fastapi import FastAPI
from app.routers import auth

app = FastAPI(title="InConnect API")

app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "InConnect backend is alive"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
