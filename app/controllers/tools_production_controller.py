from fastapi import APIRouter, Depends, Path, Body
from sqlalchemy.orm import Session
from app.config.database_dependencies import get_db
from app.utils import database_crud
from app.validator.tool_production_schema_validator import ProductionCreate, ProductionUpdate

router = APIRouter()

# Routes defined for CRUD operations on Tools Production.

@router.post("/tools/{tool_id}/production")
def add_production(tool_id:  int = Path(..., gt=0), data: ProductionCreate = Body(...), db: Session = Depends(get_db)):
    return database_crud.create_production(db, tool_id, data)

@router.get("/tools/{tool_id}/production")
def get_production(tool_id:  int = Path(..., gt=0), db: Session = Depends(get_db)):
    return database_crud.get_production_by_tool(db, tool_id)


@router.patch("/tools/{tool_id}/production/{production_tool_id}")
def update_production( tool_id:  int = Path(..., gt=0), 
                      production_tool_id :  int = Path(..., gt=0), 
                      data: ProductionUpdate =Body(...), 
                      db: Session = Depends(get_db)):
    return database_crud.update_production_by_tool(db, production_tool_id, data)

@router.delete("/tools/{tool_id}/production/{production_tool_id}")
def delete_production( tool_id:  int = Path(..., gt=0), 
                       production_tool_id :  int = Path(..., gt=0),
                       db: Session = Depends(get_db)):
    return database_crud.delete_production_by_tool(db, production_tool_id)