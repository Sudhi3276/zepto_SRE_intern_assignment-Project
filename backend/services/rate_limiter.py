"""Rate limiting service using token bucket algorithm."""

from redis import Redis


class RateLimiter:
    """Token bucket rate limiter."""

    def __init__(self, redis_client: Redis, rate: int = 10000, window: int = 1):
        """Initialize rate limiter.
        
        Args:
            redis_client: Redis client instance
            rate: Number of tokens allowed per window
            window: Time window in seconds
        """
        self.redis = redis_client
        self.rate = rate
        self.window = window

    def is_allowed(self, client_id: str) -> bool:
        """Check if a request is allowed.
        
        Args:
            client_id: Unique identifier for the client (IP, API key, etc.)
            
        Returns:
            True if request is allowed, False if rate limit exceeded
        """
        key = f"rate_limit:{client_id}"
        current = self.redis.get(key)
        
        if current is None:
            # First request in window
            self.redis.setex(key, self.window, self.rate - 1)
            return True
        
        tokens = int(current)
        if tokens > 0:
            self.redis.decr(key)
            return True
        
        return False

    def get_remaining_tokens(self, client_id: str) -> int:
        """Get remaining tokens for a client.
        
        Args:
            client_id: Unique identifier for the client
            
        Returns:
            Number of remaining tokens
        """
        key = f"rate_limit:{client_id}"
        current = self.redis.get(key)
        return int(current) if current else self.rate
