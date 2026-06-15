from typing import Optional
from app.core.config import settings

class ModelRouter:
    """
    Intelligently routes inference requests between Local models (Ollama)
    and Cloud models (OpenAI/Gemini) depending on the task requirements.
    """
    def __init__(self):
        self.local_url = settings.OLLAMA_BASE_URL
        self.default_local = settings.PRIMARY_LOCAL_MODEL
        
    async def generate_response(self, prompt: str, requires_cloud: bool = False) -> str:
        if requires_cloud and (settings.OPENAI_API_KEY or settings.GEMINI_API_KEY):
            return await self._call_cloud_model(prompt)
        else:
            return await self._call_local_model(prompt)

    async def _call_local_model(self, prompt: str) -> str:
        # Placeholder for LangChain/Ollama integration
        return f"[Local: {self.default_local}] Simulated response for: {prompt}"

    async def _call_cloud_model(self, prompt: str) -> str:
        # Placeholder for LangChain/OpenAI integration
        return f"[Cloud: OpenAI/Gemini] Simulated response for: {prompt}"

model_router = ModelRouter()
