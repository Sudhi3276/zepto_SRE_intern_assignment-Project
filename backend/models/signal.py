"""Signal model for incident signals."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class SignalCreate(BaseModel):
    """Schema for creating a signal."""
    component_id: str
    severity: str  # HIGH, MEDIUM, LOW
    message: str
    timestamp: Optional[datetime] = None
    metadata: Optional[dict] = None


class Signal(SignalCreate):
    """Signal model with database fields."""
    id: str
    work_item_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
