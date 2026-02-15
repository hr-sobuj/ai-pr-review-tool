import requests
from config.settings import OLLAMA_HOST, MODEL_NAME

class ModelManager:
    def ensure_model(self):
        response = requests.post(
            f"{OLLAMA_HOST}/api/pull",
            json={"name": MODEL_NAME}
        )
        if response.status_code != 200:
            raise Exception(f"Failed to pull model {MODEL_NAME}: {response.status_code} - {response.text}")