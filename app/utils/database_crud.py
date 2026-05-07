from app.models import tool_model, tool_performance_model, tool_production_model, machinemodel_model, make_model
from app.utils.database_helpers import get_by_Id
from sqlalchemy.orm import joinedload
from fastapi import HTTPException

# DB function to create record.
def create_record(db, model, data, **extra_fields):
    payload = data.dict()
    payload.update(extra_fields) 

    obj = model(**payload)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {
        "success": True,
        "data": obj
    }

# DB function to find a record by id if exist and then update record.
def update_record(db, model, record_id, data):
    obj = get_by_Id(db, model, record_id)
    payload = data.dict(exclude_unset=True)
    if not payload:
        raise HTTPException(
            status_code=400,
            detail="Request body cannot be empty"
        )
    for key, value in payload.items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return {
        "success": True,
        "data": obj
    }

# DB function to find a record by id if exist and then delete record.
def delete_record(db, model, record_id):
    obj = get_by_Id(db, model, record_id)

    db.delete(obj)
    db.commit()
    return {
        "success": True,
        "message": f"{model.__name__} deleted successfully"
    }

# Tools CRUD Functions 

def create_tool(db, tool):
    return create_record(db, tool_model.Tool, tool)

def get_tools(db):
    obj = db.query(tool_model.Tool).options( joinedload(tool_model.Tool.model).joinedload(machinemodel_model.Model.make) ).all()
    if not obj:
        raise HTTPException(status_code=404,detail=f"{tool_model.Tool.__name__} not found")
    return obj;

def get_tool(db, tool_id):
    obj = db.query(tool_model.Tool).filter(tool_model.Tool.id == tool_id).options( joinedload(tool_model.Tool.model).joinedload(machinemodel_model.Model.make) ).first();
    if not obj:
        raise HTTPException(status_code=404,detail=f"{tool_model.Tool.__name__} not found")
    return obj;

def update_tool(db, tool_id, data):
    return update_record(db, tool_model.Tool, tool_id, data)

# def delete_tool(db, tool_id):
#     return delete_record(db, tool_model.Tool, tool_id)




# Tool Production CRUD Functions 

def create_production(db, tool_id, data):
    return create_record(db, tool_production_model.ToolProduction, data, tool_id = tool_id)

def get_production_by_tool(db, tool_id):
    return db.query(tool_production_model.ToolProduction).filter_by(tool_id = tool_id).all()

def update_production_by_tool(db, production_id, data):
    return update_record(db, tool_production_model.ToolProduction, production_id, data)

def delete_production_by_tool(db, production_id):
    return delete_record(db, tool_production_model.ToolProduction, production_id)




# Tool Performance CRUD Functions 

def create_performance(db, tool_id, data):
    return create_record(db, tool_performance_model.ToolPerformance, data,tool_id = tool_id)

def get_performance_by_tool(db, tool_id):
    return db.query(tool_performance_model.ToolPerformance).filter_by(tool_id = tool_id).all()

def update_performance_by_tool(db, performance_id, data):
    return update_record(db, tool_performance_model.ToolPerformance, performance_id, data)

def delete_performance_by_tool(db, performance_id):
    return delete_record(db, tool_performance_model.ToolPerformance, performance_id)


# Make Read Functions 

def get_make(db):
    obj = db.query(make_model.Make).all()
    if not obj:
        raise HTTPException(status_code=404,detail=f"{make_model.Make.__name__} not found")
    return obj;


# Make Read Functions 

def get_model(db):
    obj = db.query(machinemodel_model.Model).all()
    if not obj:
        raise HTTPException(status_code=404,detail=f"{machinemodel_model.Model.__name__} not found")
    return obj;