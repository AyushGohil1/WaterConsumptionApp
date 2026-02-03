from pydantic import BaseModel, Field, field_validator
from datetime import date
from typing import Optional
from enum import Enum

class UsageType(str, Enum):
    DRINKING = "Drinking"
    COOKING = "Cooking"
    WASHING = "Washing"
    BATHING = "Bathing"
    OTHERS = "Others"

class WaterUsageBase(BaseModel):
    date: date
    amount: float = Field(gt=0, description="Water amount must be a positive number")
    usage_type: UsageType
    custom_type: Optional[str] = None
    
    @field_validator('date')
    @classmethod
    def date_not_empty(cls, v):
        if v is None:
            raise ValueError('Date cannot be empty')
        return v
    
    @field_validator('custom_type')
    @classmethod
    def validate_custom_type(cls, v, info):
        if info.data.get('usage_type') == UsageType.OTHERS and not v:
            raise ValueError('Custom type is required when usage type is Others')
        return v

class WaterUsageCreate(WaterUsageBase):
    pass

class WaterUsageUpdate(WaterUsageBase):
    pass

class WaterUsageResponse(WaterUsageBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True
