import requests
from config.settings import OLLAMA_HOST, MODEL_NAME

class LLMClient:
    def generate(self, prompt):
        response = requests.post(
            f"{OLLAMA_HOST}/api/generate",
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.1
                }
            }
        )
        return response.json()["response"]