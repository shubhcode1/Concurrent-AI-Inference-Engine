
from cachetools import TTLCache
from threading import RLock
from app.config import settings


class PredictionCache:

    def __init__(self):

        self.cache = TTLCache(
            maxsize=settings.CACHE_SIZE,
            ttl=settings.CACHE_TTL
        )

        self.lock = RLock()

        self.hits = 0
        self.misses = 0

    def get(self, key):

        with self.lock:

            result = self.cache.get(key)

            if result is not None:
                self.hits += 1
                return result

            self.misses += 1
            return None

    def set(self, key, value):

        with self.lock:
            self.cache[key] = value

    def get_stats(self):

        with self.lock:

            return {
                "cache_size": len(self.cache),
                "cache_hits": self.hits,
                "cache_misses": self.misses
            }


prediction_cache = PredictionCache()
