from fastapi import FastAPI

app = FastAPI(title="InConnect API")

@app.get("/")
def read_root():
    return {"message": "InConnect backend is alive"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
