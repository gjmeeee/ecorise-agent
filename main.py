from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "EcoRise AI Server Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
