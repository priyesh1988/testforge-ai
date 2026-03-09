from __future__ import annotations

from fastapi import FastAPI
from app.models.schemas import GenerateRequest, GenerateResponse
from app.service import GenerationService

app = FastAPI(title="TestForge AI MVP", version="0.1.0")
service = GenerationService()


@app.get("/health")
def health() -> dict[str, bool]:
    return {"ok": True}


@app.post("/v1/generate-tests", response_model=GenerateResponse)
def generate_tests(req: GenerateRequest) -> GenerateResponse:
    return service.generate(req)
