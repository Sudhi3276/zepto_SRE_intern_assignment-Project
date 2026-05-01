"""Debounce engine service."""

import json
from typing import Optional
from redis import Redis


class DebounceEngine:
    """Handles signal debouncing using Redis."""

    def __init__(self, redis_client: Redis, debounce_window_sec: int = 10):
        """Initialize debounce engine.
        
        Args:
            redis_client: Redis client instance
            debounce_window_sec: Time window in seconds for debouncing (default: 10s)
        """
        self.redis = redis_client
        self.window = debounce_window_sec

    def should_create_work_item(self, component_id: str) -> bool:
        """Check if a new work item should be created.
        
        If component_id already exists in Redis, append the signal.
        If not, return True to create a new work item.
        
        Args:
            component_id: The component that triggered the signal
            
        Returns:
            True if new work item should be created, False if debounced
        """
        key = f"debounce:{component_id}"
        exists = self.redis.exists(key)
        
        if not exists:
            # Set expiry for debounce window
            self.redis.setex(key, self.window, "1")
            return True
        
        return False

    def add_signal_to_buffer(self, component_id: str, signal_data: dict) -> None:
        """Add signal to debounce buffer.
        
        Args:
            component_id: The component ID
            signal_data: Signal data dictionary
        """
        key = f"debounce:{component_id}"
        signals_key = f"signals:{component_id}"
        
        # Store signals in a list
        self.redis.lpush(signals_key, json.dumps(signal_data))
        self.redis.expire(signals_key, self.window)

    def get_buffered_signals(self, component_id: str) -> list:
        """Get all buffered signals for a component.
        
        Args:
            component_id: The component ID
            
        Returns:
            List of signal dictionaries
        """
        signals_key = f"signals:{component_id}"
        signals = self.redis.lrange(signals_key, 0, -1)
        return [json.loads(s) for s in signals]

    def clear_buffer(self, component_id: str) -> None:
        """Clear debounce buffer for a component.
        
        Args:
            component_id: The component ID
        """
        key = f"debounce:{component_id}"
        signals_key = f"signals:{component_id}"
        self.redis.delete(key, signals_key)
