from fastapi import APIRouter, Depends, Path, Body
from sqlalchemy.orm import Session
from app.config.database_dependencies import get_db
from app.utils import database_crud
from app.validator.tool_schema_validator import ToolCreate, ToolUpdate

router = APIRouter()



# @router.get("/")
# def get_wel():
#     return {"Hello World"}

@router.post("/tools")
def create_tool(tool: ToolCreate, db: Session = Depends(get_db)):
    return database_crud.create_tool(db, tool)

@router.get("/tools")
def get_tools(db: Session = Depends(get_db)):
    return database_crud.get_tools(db)

@router.get("/tools/{tool_id}")
def get_tools(tool_id : int = Path(..., gt=0), db: Session = Depends(get_db)):
    return database_crud.get_tool(db, tool_id )

@router.patch("/tools/{tool_id}")
def update_tool(tool_id: int = Path(..., gt=0), data: ToolUpdate = Body(...) , db: Session = Depends(get_db)):
    return database_crud.update_tool(db, tool_id, data)

# @router.delete("/tools/{tool_id}")
# def update_tool(tool_id: int, db: Session = Depends(get_db)):
#     return database_crud.delete_tool(db, tool_id)