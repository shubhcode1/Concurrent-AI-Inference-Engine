
import asyncio
import time
import logging

from app.core.model_manager import model_manager
from app.core.cache import prediction_cache
from app.core.metrics import metrics
from app.config import settings


logger = logging.getLogger(__name__)


# Limit concurrent model executions
inference_semaphore = asyncio.Semaphore(
    settings.MAX_CONCURRENT_INFERENCES
)


async def run_prediction(text: str):

    start_time = time.perf_counter()

    # Create a consistent cache key
    cache_key = text.strip()

    # 1. Check cache
    cached_result = prediction_cache.get(cache_key)

    if cached_result is not None:

        latency = (
            time.perf_counter() - start_time
        ) * 1000

        logger.info("Cache hit")

        return {
            **cached_result,
            "latency_ms": round(latency, 2),
            "cached": True
        }

    try:

        # 2. Control concurrent inference
        async with inference_semaphore:

            # 3. Run blocking model inference
            # outside the event loop
            result = await asyncio.to_thread(
                model_manager.predict,
                text
            )

        # 4. Measure latency
        latency = (
            time.perf_counter() - start_time
        ) * 1000

        # 5. Prepare prediction
        response = {
            "label": result["label"],
            "confidence": float(result["score"])
        }

        # 6. Store result in cache
        prediction_cache.set(
            cache_key,
            response
        )

        # 7. Record metrics
        metrics.record_success(latency)

        logger.info(
            "Prediction successful | latency=%.2f ms",
            latency
        )

        return {
            **response,
            "latency_ms": round(latency, 2),
            "cached": False
        }

    except Exception:

        metrics.record_failure()

        logger.exception("Inference failed")

        raise
