
from threading import Lock


class Metrics:

    def __init__(self):

        self.total_requests = 0
        self.successful_requests = 0
        self.failed_requests = 0

        self.total_latency = 0.0
        self.max_latency = 0.0

        self.lock = Lock()

    def record_success(self, latency):

        with self.lock:

            self.total_requests += 1
            self.successful_requests += 1

            self.total_latency += latency

            self.max_latency = max(
                self.max_latency,
                latency
            )

    def record_failure(self):

        with self.lock:

            self.total_requests += 1
            self.failed_requests += 1

    def get_stats(self):

        with self.lock:

            average = (
                self.total_latency /
                self.successful_requests
                if self.successful_requests else 0
            )

            return {
                "total_requests": self.total_requests,
                "successful_requests": self.successful_requests,
                "failed_requests": self.failed_requests,
                "average_latency_ms": round(average, 2),
                "max_latency_ms": round(self.max_latency, 2)
            }


metrics = Metrics()
