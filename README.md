---
title: "Code LLM API (CPU Basic)"
emoji: "💻"
colorFrom: "blue"
colorTo: "purple"
sdk: "docker"
app_file: "app/main.py"
pinned: false
license: "mit"
hardware: "cpu-basic"
---

# Code LLM API (CPU Basic)

This Space exposes a simple HTTP API for a small open-source code LLM
(e.g. `deepseek-ai/deepseek-coder-1.3b-base`) running on **CPU Basic
(2 vCPU, 16 GB RAM, FREE)** on Hugging Face Spaces.

It is designed to be used as a backend for coding IDE integrations
such as VS Code + Continue.dev, JetBrains + HTTP provider, etc.

## API

Base URL (once the Space is running):

```text
https://<your-username>-<space-name>.hf.space
```

### Health check

- `GET /health`
- Response: `{"status": "ok"}`

### Generate

- `POST /v1/generate`
- Request body:

```json
{
  "prompt": "Explain this Go function and suggest improvements:\n\n...",
  "max_new_tokens": 256,
  "temperature": 0.2
}
```

- Response:

```json
{
  "text": "..."
}
```

## Model

By default the container loads the model specified by the `MODEL_ID`
environment variable. Example:

- `MODEL_ID=deepseek-ai/deepseek-coder-1.3b-base`

You can change this in the Space settings or override it when building
your own Docker image.
