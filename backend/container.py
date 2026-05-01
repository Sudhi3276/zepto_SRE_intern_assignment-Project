"""Dependency injection container."""

from functools import lru_cache
from .services import (
    DebounceEngine,
    RateLimiter,
    AlertingEngine,
    MetricsCollector,
    RCAValidator,
)
from .clients import get_redis_client, get_mongo_client, get_kafka_producer


class Container:
    """Service container for dependency injection."""

    @staticmethod
    @lru_cache
    def get_debounce_engine():
        """Get debounce engine instance."""
        redis_client = get_redis_client()
        return DebounceEngine(redis_client)

    @staticmethod
    @lru_cache
    def get_rate_limiter():
        """Get rate limiter instance."""
        redis_client = get_redis_client()
        return RateLimiter(redis_client, rate=10000, window=1)

    @staticmethod
    @lru_cache
    def get_alerting_engine():
        """Get alerting engine instance."""
        return AlertingEngine()

    @staticmethod
    @lru_cache
    def get_metrics_collector():
        """Get metrics collector instance."""
        return MetricsCollector()

    @staticmethod
    def get_rca_validator():
        """Get RCA validator."""
        return RCAValidator()

    @staticmethod
    def get_mongo_client():
        """Get MongoDB client."""
        return get_mongo_client()

    @staticmethod
    def get_kafka_producer():
        """Get Kafka producer."""
        return get_kafka_producer()
