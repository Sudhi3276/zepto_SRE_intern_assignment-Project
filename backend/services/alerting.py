"""Alerting service with strategy pattern."""

from abc import ABC, abstractmethod


class AlertStrategy(ABC):
    """Abstract base class for alert strategies."""

    @abstractmethod
    def send_alert(self, incident_id: str, message: str) -> None:
        """Send alert.
        
        Args:
            incident_id: ID of the incident
            message: Alert message
        """
        pass


class P0Alert(AlertStrategy):
    """Critical alert strategy for P0 severity."""

    def send_alert(self, incident_id: str, message: str) -> None:
        """Send P0 alert (immediate notification).
        
        Args:
            incident_id: ID of the incident
            message: Alert message
        """
        # TODO: Implement P0 alert logic (email, SMS, PagerDuty)
        print(f"[P0 ALERT] {incident_id}: {message}")


class P1Alert(AlertStrategy):
    """High alert strategy for P1 severity."""

    def send_alert(self, incident_id: str, message: str) -> None:
        """Send P1 alert.
        
        Args:
            incident_id: ID of the incident
            message: Alert message
        """
        # TODO: Implement P1 alert logic
        print(f"[P1 ALERT] {incident_id}: {message}")


class P2Alert(AlertStrategy):
    """Low alert strategy for P2 severity."""

    def send_alert(self, incident_id: str, message: str) -> None:
        """Send P2 alert (dashboard only).
        
        Args:
            incident_id: ID of the incident
            message: Alert message
        """
        # TODO: Implement P2 alert logic (dashboard notification)
        print(f"[P2 ALERT] {incident_id}: {message}")


class AlertingEngine:
    """Alerting engine that uses strategy pattern."""

    STRATEGY_MAP = {
        "HIGH": P0Alert(),
        "MEDIUM": P1Alert(),
        "LOW": P2Alert(),
    }

    @staticmethod
    def send_alert(severity: str, incident_id: str, message: str) -> None:
        """Send alert based on severity.
        
        Args:
            severity: Incident severity (HIGH, MEDIUM, LOW)
            incident_id: ID of the incident
            message: Alert message
        """
        strategy = AlertingEngine.STRATEGY_MAP.get(severity)
        if strategy:
            strategy.send_alert(incident_id, message)
