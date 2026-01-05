"""
Endpoints for announcement management
"""

from fastapi import APIRouter
from typing import List, Dict, Any

from ..database import announcements_collection

router = APIRouter(
    prefix="/announcements",
    tags=["announcements"]
)


@router.get("/", response_model=List[Dict[str, Any]])
def get_active_announcements() -> List[Dict[str, Any]]:
    """
    Get all active announcements
    """
    announcements = []
    for announcement in announcements_collection.find({"active": True}, {"_id": 0}):
        announcements.append(announcement)
    
    return announcements
