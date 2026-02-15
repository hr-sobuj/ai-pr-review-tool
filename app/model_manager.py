import requests
from config.settings import OLLAMA_HOST, MODEL_NAME

class ModelManager:
    def ensure_model(self):
        requests.post(
            f"{OLLAMA_HOST}/api/pull",
            json={"name": MODEL_NAME}
        )