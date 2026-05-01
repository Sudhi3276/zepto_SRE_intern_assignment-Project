"""RCA validation logic."""

from typing import Tuple


class RCAValidator:
    """Validates Root Cause Analysis data."""

    @staticmethod
    def validate(root_cause: str, fix: str, prevention: str = None) -> Tuple[bool, str]:
        """Validate RCA fields.
        
        Args:
            root_cause: Root cause description
            fix: Fix description
            prevention: Prevention measures (optional)
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not root_cause or root_cause.strip() == "":
            return False, "Root cause cannot be empty"
        
        if not fix or fix.strip() == "":
            return False, "Fix cannot be empty"
        
        if len(root_cause) < 10:
            return False, "Root cause must be at least 10 characters"
        
        if len(fix) < 10:
            return False, "Fix must be at least 10 characters"
        
        return True, ""

    @staticmethod
    def validate_and_raise(root_cause: str, fix: str, prevention: str = None) -> None:
        """Validate RCA fields and raise exception on failure.
        
        Args:
            root_cause: Root cause description
            fix: Fix description
            prevention: Prevention measures (optional)
            
        Raises:
            ValueError: If validation fails
        """
        is_valid, error_msg = RCAValidator.validate(root_cause, fix, prevention)
        if not is_valid:
            raise ValueError(f"RCA validation failed: {error_msg}")
