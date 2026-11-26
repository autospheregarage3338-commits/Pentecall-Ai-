import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="PENTECALL AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://autospheregarage3338-commits.github.io"
    ],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "app": "PENTECALL AI",
        "status": "Backend running",
        "message": "One Voice. Unlimited Connections."
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "sarvam_configured": bool(
            os.getenv("SARVAM_API_KEY")
        )
    }
