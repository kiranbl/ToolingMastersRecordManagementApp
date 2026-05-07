from pydantic import (BaseModel, Field)
from typing import Optional

# Schema validators for create and update tool production data 
class ProductionCreate(BaseModel):

    tool_part_code: str = Field(..., min_length=2, max_length=100)
    cavities: int = Field(..., gt=0)
    cavity_start: int = Field(..., ge=0)
    cavity_end: int = Field(..., ge=0)
    weight_all_parts: int = Field(..., ge=0)
    weight_runner: int = Field(..., ge=0)
    weight_shot: int = Field(..., ge=0)



class ProductionUpdate(BaseModel):

    tool_part_code: Optional[str] = Field(None, min_length=2, max_length=100)
    cavities: Optional[int] = Field(None, gt=0)
    cavity_start: Optional[int] = Field(None, ge=0)
    cavity_end: Optional[int] = Field(None, ge=0)
    weight_all_parts: Optional[int] = Field(None, ge=0)
    weight_runner: Optional[int] = Field(None, ge=0)
    weight_shot: Optional[int] = Field(None, ge=0)