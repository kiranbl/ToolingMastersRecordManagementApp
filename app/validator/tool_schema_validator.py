from pydantic import BaseModel, Field, model_validator
from typing import Optional, Literal

# Schema validators for create and update tool data 
class ToolCreate(BaseModel):

    tool_id: str = Field(..., min_length=2, max_length=50)
    tool_type: Literal[
        "injection_mould",
        "cnc_tooling",
        "die_casting",
        "die_press"
    ]
    life_status: Literal[
        "active",
        "inactive"
    ]
    asset_owner: Literal[
        "client",
        "inhouse",
        "third_party"
    ]
    model_id: int
    lifecycle_limit: int = Field(..., gt=0)
    lifecycle_initial_value: int = Field(..., ge=0)
    control_unit: str = Field(..., min_length=2, max_length=50)


class ToolUpdate(BaseModel):

    tool_id: Optional[str] = Field(None, min_length=2, max_length=50)
    tool_type: Optional[
        Literal[
            "injection_mould",
            "cnc_tooling",
            "die_casting",
            "die_press"
        ]
    ] = None
    life_status: Optional[
        Literal[
            "active",
            "inactive"
        ]
    ] = None
    asset_owner: Optional[
        Literal[
            "client",
            "inhouse",
            "third_party"
        ]
    ] = None
    model_id: Optional[int] = None
    lifecycle_limit: Optional[int] = Field( None, gt=0)
    lifecycle_initial_value: Optional[int] = Field( None, ge=0)
    control_unit: Optional[str] = Field(None, min_length=2, max_length=50)

