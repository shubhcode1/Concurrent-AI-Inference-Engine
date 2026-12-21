
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    APP_NAME = "Concurrent AI Inference Engine"

    MODEL_NAME = os.getenv(
        "MODEL_NAME",
        "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    )

    MAX_CONCURRENT_INFERENCES = int(
        os.getenv("MAX_CONCURRENT_INFERENCES", "2")
    )

    CACHE_SIZE = int(
        os.getenv("CACHE_SIZE", "1000")
    )

    CACHE_TTL = int(
        os.getenv("CACHE_TTL", "300")
    )

settings = Settings()
