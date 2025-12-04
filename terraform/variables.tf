variable "huggingface_token" {
  type        = string
  description = "Hugging Face API token with write access to Spaces."
  sensitive   = true
}

variable "space_name" {
  type        = string
  description = "Space name (without username), e.g. code-llm-api"
}

variable "private" {
  type        = bool
  description = "Whether the Space should be private."
  default     = false
}
