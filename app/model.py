import os
from functools import lru_cache

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


def _get_device() -> str:
    return "cuda" if torch.cuda.is_available() else "cpu"


@lru_cache(maxsize=1)
def load_model():
    """
    Lazy-load model and tokenizer.

    MODEL_ID defaults to deepseek-ai/deepseek-coder-1.3b-base,
    but can be overridden via environment variable.
    """
    model_id = os.getenv("MODEL_ID", "deepseek-ai/deepseek-coder-1.3b-base")

    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        trust_remote_code=True,
        torch_dtype=torch.float32,
    )

    device = _get_device()
    model.to(device)
    model.eval()

    return tokenizer, model, device


@torch.no_grad()
def generate(
    prompt: str,
    max_new_tokens: int = 256,
    temperature: float = 0.2,
    top_p: float = 0.95,
) -> str:
    """
    Simple single-turn completion for IDE usage.
    """
    tokenizer, model, device = load_model()

    inputs = tokenizer(prompt, return_tensors="pt").to(device)
    output_ids = model.generate(
        **inputs,
        max_new_tokens=max_new_tokens,
        do_sample=True,
        temperature=temperature,
        top_p=top_p,
        pad_token_id=tokenizer.eos_token_id,
    )

    generated_ids = output_ids[0, inputs["input_ids"].shape[1] :]
    text = tokenizer.decode(generated_ids, skip_special_tokens=True)
    return text.strip()
