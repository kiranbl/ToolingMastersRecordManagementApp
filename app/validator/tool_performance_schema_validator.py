from pydantic import BaseModel, Field
from datetime import date
from typing import Literal, Optional

# Schema validators for create and update tool perfomance data 
class PerformanceCreate(BaseModel):
    start_date: date
    end_date: date
    performance: int = Field(..., ge=0)
    cumulative: int = Field(..., ge=0)
    uom: Literal["shots", "microns"]


class PerformanceUpdate(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    performance: Optional[int] = Field(None, ge=0)
    cumulative: Optional[int] = Field(None, ge=0)
    uom: Optional[Literal["shots", "microns"]] = None