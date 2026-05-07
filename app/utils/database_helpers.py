from fastapi import HTTPException

# DB function to find a record by id and if none found return error
def get_by_Id(db, model, record_id):

    obj = db.query(model).filter(model.id == record_id).first()

    if not obj:
        raise HTTPException(
            status_code=404,
            detail=f"{model.__name__} not found"
        )

    return obj