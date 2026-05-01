"""Work item model for incidents."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class WorkItemCreate(BaseModel):
    """Schema for creating a work item."""
    component_id: str
    severity: str  # HIGH, MEDIUM, LOW
    status: str = "OPEN"  # OPEN, INVESTIGATING, RESOLVED, CLOSED
    start_time: datetime


class WorkItem(WorkItemCreate):
    """Work item model with database fields."""
    id: str
    end_time: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WorkItemUpdate(BaseModel):
    """Schema for updating a work item."""
    status: Optional[str] = None
    end_time: Optional[datetime] = None
