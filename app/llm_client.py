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
        if response.status_code != 200:
            raise Exception(f"Ollama API error: {response.status_code} - {response.text}")
        data = response.json()
        if 'response' not in data:
            raise Exception(f"Unexpected response from Ollama: {data}")
        return data["response"]