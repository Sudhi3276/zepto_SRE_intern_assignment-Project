"""Root Cause Analysis (RCA) model."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class RCACreate(BaseModel):
    """Schema for creating an RCA."""
    work_item_id: str
    root_cause: str
    fix: str
    prevention: Optional[str] = None


class RCA(RCACreate):
    """RCA model with database fields."""
    id: str
    created_at: datetime
    updated_at: datetime
    submitted_at: datetime

    class Config:
        from_attributes = True
