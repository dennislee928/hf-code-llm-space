output "space_id" {
  value = huggingface-spaces_space.code_llm.id
}

output "space_name" {
  value = huggingface-spaces_space.code_llm.name
}

output "space_url" {
  value = "https://huggingface.co/spaces/${huggingface-spaces_space.code_llm.author}/${huggingface-spaces_space.code_llm.name}"
}
