
from abc import ABC, abstractmethod
import requests
from google import genai


class LLMProvider(ABC):
    """Common interface implemented by every LLM provider."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass


class GeminiProvider(LLMProvider):

    def __init__(self, api_key: str, model: str = "gemini-3.8-flash"):
        if not api_key:
            raise ValueError("Gemini API key is required.")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text or ""


class OllamaProvider(LLMProvider):

    def __init__(
        self,
        model: str = "llama3.2",
        url: str = "http://localhost:11434/api/generate"
    ):
        self.model = model
        self.url = url

    def generate(self, prompt: str) -> str:
        try:
            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()
            return response.json()["response"]

        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError(
                "Cannot connect to Ollama. Open Ollama and make sure it is running."
            ) from exc

        except requests.exceptions.Timeout as exc:
            raise RuntimeError(
                "Ollama request timed out. Try again."
            ) from exc


class LLMClient:
    """Application-facing client; provider can be swapped without changing callers."""

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def generate(self, prompt: str) -> str:
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        return self.provider.generate(prompt.strip())
