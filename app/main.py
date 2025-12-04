from fastapi import FastAPI
from pydantic import BaseModel

from .model import generate


class GenerateRequest(BaseModel):
    prompt: str
    max_new_tokens: int = 256
    temperature: float = 0.2


class GenerateResponse(BaseModel):
    text: str


app = FastAPI(title="Code LLM API (CPU Basic)")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/generate", response_model=GenerateResponse)
def generate_endpoint(body: GenerateRequest) -> GenerateResponse:
    text = generate(
        prompt=body.prompt,
        max_new_tokens=body.max_new_tokens,
        temperature=body.temperature,
    )
    return GenerateResponse(text=text)
