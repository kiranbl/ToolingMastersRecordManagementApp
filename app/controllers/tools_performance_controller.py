from fastapi import APIRouter, Depends, Path, Body
from sqlalchemy.orm import Session
from app.config.database_dependencies import get_db
from app.utils import database_crud

from app.validator.tool_performance_schema_validator import PerformanceCreate, PerformanceUpdate


router = APIRouter()

@router.post("/tools/{tool_id}/performance")
def add_performance( tool_id:  int = Path(..., gt=0), 
                     data: PerformanceCreate = Body(...), 
                     db: Session = Depends(get_db)):
    return database_crud.create_performance(db, tool_id, data)

@router.get("/tools/{tool_id}/performance")
def get_performance(tool_id:  int = Path(..., gt=0), db: Session = Depends(get_db)):
    return database_crud.get_performance_by_tool(db, tool_id)

@router.patch("/tools/{tool_id}/performance/{performance_tool_id}")
def update_performance( tool_id:  int = Path(..., gt=0),
                        performance_tool_id : int = Path(..., gt=0),
                        data: PerformanceUpdate = Body(...), db: Session = Depends(get_db)):
    return database_crud.update_performance_by_tool(db, performance_tool_id, data)

@router.delete("/tools/{tool_id}/performance/{performance_tool_id}")
def delete_performance( tool_id:  int = Path(..., gt=0),
                        performance_tool_id:  int = Path(..., gt=0), 
                        db: Session = Depends(get_db)):
    return database_crud.delete_performance_by_tool(db, performance_tool_id)