terraform {
  required_providers {
    huggingface-spaces = {
      source  = "strickvl/huggingface-spaces"
      version = "0.0.4"
    }
  }
}

provider "huggingface-spaces" {
  token = var.huggingface_token
}

resource "huggingface-spaces_space" "code_llm" {
  name     = var.space_name
  private  = var.private

  sdk      = "docker"
  hardware = "cpu-basic"

  variables = {
    MODEL_ID = "deepseek-ai/deepseek-coder-1.3b-base"
  }
}
