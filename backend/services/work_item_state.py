"""Work item state machine using state pattern."""

from abc import ABC, abstractmethod
from typing import Optional


class WorkItemState(ABC):
    """Abstract base class for work item states."""

    @abstractmethod
    def next(self, context: 'WorkItemStateMachine') -> None:
        """Transition to next state.
        
        Args:
            context: Work item state machine context
        """
        pass

    @abstractmethod
    def can_close(self) -> bool:
        """Check if state can transition to CLOSED."""
        pass


class OpenState(WorkItemState):
    """Open state - incident just created."""

    def next(self, context: 'WorkItemStateMachine') -> None:
        """Transition to INVESTIGATING state."""
        context.set_state(InvestigatingState())

    def can_close(self) -> bool:
        """Cannot close from OPEN state."""
        return False


class InvestigatingState(WorkItemState):
    """Investigating state - actively investigating the incident."""

    def next(self, context: 'WorkItemStateMachine') -> None:
        """Transition to RESOLVED state."""
        context.set_state(ResolvedState())

    def can_close(self) -> bool:
        """Cannot close from INVESTIGATING state."""
        return False


class ResolvedState(WorkItemState):
    """Resolved state - incident is resolved."""

    def next(self, context: 'WorkItemStateMachine') -> None:
        """Transition to CLOSED state."""
        context.set_state(ClosedState())

    def can_close(self) -> bool:
        """Can close from RESOLVED state (requires RCA)."""
        return True


class ClosedState(WorkItemState):
    """Closed state - incident is fully closed with RCA."""

    def next(self, context: 'WorkItemStateMachine') -> None:
        """Cannot transition from CLOSED state."""
        raise Exception("Cannot transition from CLOSED state")

    def can_close(self) -> bool:
        """Already closed."""
        return True


class WorkItemStateMachine:
    """State machine for work item transitions."""

    def __init__(self):
        """Initialize with OPEN state."""
        self._state: WorkItemState = OpenState()

    def set_state(self, state: WorkItemState) -> None:
        """Set the current state.
        
        Args:
            state: New state object
        """
        self._state = state

    def get_state(self) -> str:
        """Get current state name.
        
        Returns:
            State name (OPEN, INVESTIGATING, RESOLVED, CLOSED)
        """
        return self._state.__class__.__name__.replace("State", "").upper()

    def transition(self) -> None:
        """Transition to next state."""
        self._state.next(self)

    def can_close(self) -> bool:
        """Check if current state can transition to CLOSED."""
        return self._state.can_close()
