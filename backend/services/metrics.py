"""Metrics and observability service."""

from datetime import datetime
from typing import Optional
from dataclasses import dataclass


@dataclass
class HealthMetrics:
    """Health metrics for the system."""
    signals_per_sec: float
    queue_lag_ms: int
    db_latency_ms: int
    active_incidents: int
    timestamp: datetime

    def to_dict(self):
        """Convert to dictionary."""
        return {
            "signals_per_sec": self.signals_per_sec,
            "queue_lag_ms": self.queue_lag_ms,
            "db_latency_ms": self.db_latency_ms,
            "active_incidents": self.active_incidents,
            "timestamp": self.timestamp.isoformat(),
        }


class MetricsCollector:
    """Collects and aggregates metrics."""

    def __init__(self):
        """Initialize metrics collector."""
        self.signal_count = 0
        self.last_reset = datetime.now()

    def record_signal(self) -> None:
        """Record a signal arrival."""
        self.signal_count += 1

    def get_signals_per_sec(self) -> float:
        """Calculate signals per second.
        
        Returns:
            Signals per second
        """
        elapsed = (datetime.now() - self.last_reset).total_seconds()
        if elapsed == 0:
            return 0
        return self.signal_count / elapsed

    def reset(self) -> None:
        """Reset metrics."""
        self.signal_count = 0
        self.last_reset = datetime.now()
