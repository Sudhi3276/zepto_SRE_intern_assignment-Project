"""Work Items API endpoints."""

from fastapi import APIRouter, HTTPException
from typing import List

router = APIRouter(prefix="/api/work-items", tags=["work-items"])


@router.get("")
async def list_work_items(status: str = None, severity: str = None):
    """List work items with optional filtering.
    
    Args:
        status: Filter by status (OPEN, INVESTIGATING, RESOLVED, CLOSED)
        severity: Filter by severity (HIGH, MEDIUM, LOW)
        
    Returns:
        List of work items
    """
    # TODO: Implement work item listing
    # Query from PostgreSQL
    # Sort by severity
    pass


@router.get("/{work_item_id}")
async def get_work_item(work_item_id: str):
    """Get a specific work item.
    
    Args:
        work_item_id: Work item ID
        
    Returns:
        Work item object with signals and RCA
    """
    # TODO: Implement work item retrieval
    # Get from PostgreSQL
    # Get signals from MongoDB
    pass


@router.patch("/{work_item_id}")
async def update_work_item(work_item_id: str, update_data: dict):
    """Update a work item status.
    
    Args:
        work_item_id: Work item ID
        update_data: Status update
        
    Returns:
        Updated work item
    """
    # TODO: Implement work item update
    # Validate state transition
    # Update PostgreSQL
    pass


@router.get("/{work_item_id}/signals")
async def get_work_item_signals(work_item_id: str):
    """Get all signals for a work item.
    
    Args:
        work_item_id: Work item ID
        
    Returns:
        List of signals
    """
    # TODO: Implement signal retrieval
    # Query from MongoDB
    pass
