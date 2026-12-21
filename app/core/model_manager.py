
from transformers import pipeline
from app.config import settings
from threading import Lock

class ModelManager:

    def __init__(self):
        self.model = None
        self.is_loaded = False
        self.inference_lock = Lock()


    def load_model(self):

        if self.is_loaded:
            return

        print("Loading AI model...")

        self.model = pipeline(
            task="sentiment-analysis",
            model=settings.MODEL_NAME,
            device=-1
        )

        self.is_loaded = True

        print("Model loaded successfully!")

    def predict(self, text: str):

        if not self.is_loaded:
            raise RuntimeError("Model is not loaded")

        with self.inference_lock:
            result = self.model(text)

        return result[0]

    def unload_model(self):

        self.model = None
        self.is_loaded = False


model_manager = ModelManager()
