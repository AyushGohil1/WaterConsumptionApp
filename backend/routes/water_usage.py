from fastapi import APIRouter, HTTPException, status, Depends, Header
from typing import List, Optional
from datetime import date
from schemas.water_usage import WaterUsageCreate, WaterUsageUpdate, WaterUsageResponse
from utils.auth import verify_token, get_user

router = APIRouter(prefix="/water-usage", tags=["Water Usage"])

# In-memory storage (will be replaced with PostgreSQL)
water_usage_db = []
next_id = 1

def get_current_user_id(authorization: str = Header(None)):
    """Get current user ID from authorization header"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid authorization header"
        )
    
    token = authorization.replace("Bearer ", "")
    email = verify_token(token)
    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
    user = get_user(email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user["id"]

@router.post("/", response_model=WaterUsageResponse, status_code=status.HTTP_201_CREATED)
def create_water_usage(usage: WaterUsageCreate, user_id: int = Depends(get_current_user_id)):
    """Create a new water usage entry"""
    global next_id
    
    usage_dict = usage.model_dump()
    usage_dict["id"] = next_id
    usage_dict["user_id"] = user_id
    usage_dict["date"] = str(usage_dict["date"])  # Convert date to string for storage
    
    water_usage_db.append(usage_dict)
    next_id += 1
    
    return usage_dict

@router.get("/", response_model=List[WaterUsageResponse])
def get_all_water_usage(
    user_id: int = Depends(get_current_user_id),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    """Get all water usage entries for the current user"""
    user_entries = [entry for entry in water_usage_db if entry["user_id"] == user_id]
    
    # Filter by date range if provided
    if start_date:
        user_entries = [entry for entry in user_entries if entry["date"] >= start_date]
    if end_date:
        user_entries = [entry for entry in user_entries if entry["date"] <= end_date]
    
    return user_entries

@router.get("/{usage_id}", response_model=WaterUsageResponse)
def get_water_usage(usage_id: int, user_id: int = Depends(get_current_user_id)):
    """Get a specific water usage entry"""
    entry = next((entry for entry in water_usage_db if entry["id"] == usage_id), None)
    
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Water usage entry not found"
        )
    
    if entry["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this entry"
        )
    
    return entry

@router.put("/{usage_id}", response_model=WaterUsageResponse)
def update_water_usage(
    usage_id: int,
    usage: WaterUsageUpdate,
    user_id: int = Depends(get_current_user_id)
):
    """Update a water usage entry"""
    entry_index = next((i for i, entry in enumerate(water_usage_db) if entry["id"] == usage_id), None)
    
    if entry_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Water usage entry not found"
        )
    
    if water_usage_db[entry_index]["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this entry"
        )
    
    usage_dict = usage.model_dump()
    usage_dict["id"] = usage_id
    usage_dict["user_id"] = user_id
    usage_dict["date"] = str(usage_dict["date"])
    
    water_usage_db[entry_index] = usage_dict
    
    return usage_dict

@router.delete("/{usage_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_water_usage(usage_id: int, user_id: int = Depends(get_current_user_id)):
    """Delete a water usage entry"""
    entry_index = next((i for i, entry in enumerate(water_usage_db) if entry["id"] == usage_id), None)
    
    if entry_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Water usage entry not found"
        )
    
    if water_usage_db[entry_index]["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this entry"
        )
    
    water_usage_db.pop(entry_index)
    
    return None

@router.get("/stats/daily-total", response_model=dict)
def get_daily_total(target_date: str, user_id: int = Depends(get_current_user_id)):
    """Get total water usage for a specific date"""
    daily_entries = [
        entry for entry in water_usage_db 
        if entry["user_id"] == user_id and entry["date"] == target_date
    ]
    
    total = sum(entry["amount"] for entry in daily_entries)
    daily_limit = 150  # liters
    
    return {
        "date": target_date,
        "total_usage": total,
        "daily_limit": daily_limit,
        "exceeded": total > daily_limit,
        "excess_amount": max(0, total - daily_limit)
    }
