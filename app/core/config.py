"""Configuration loading entrypoint placeholder."""

from pydantic import BaseModel

class AppConfig(BaseModel):
    name: str = "houdini_gemma-rag"
    local_default: str = "ja"

class LLMConfig(BaseModel):
    provider: str = "llama_cpp"
    model_name: str = "gemma-4-4b"
    quantization: str = "Q4_K_M"

class Settings(BaseModel):
    app: AppConfig = AppConfig()
    llm: LLMConfig = LLMConfig()
