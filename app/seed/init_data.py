from app.config.database_connection import SessionLocal
from app.models.make_model import Make
from app.models.machinemodel_model import Model


def seed_master_data():
    db = SessionLocal()

    try:
        # Creating Make data and inserting them in the Make table
        if db.query(Make).count() == 0:
            makes = [
                Make(make_name="MacroSoft"),
                Make(make_name="Mocha"),
                Make(make_name="Hitashi")
            ]
            db.add_all(makes)
            db.commit()

        # Get id from the inserted make data for foreign key mapping
        macroSoft = db.query(Make).filter_by(make_name="MacroSoft").first()
        mocha = db.query(Make).filter_by(make_name="Mocha").first()
        hitashi = db.query(Make).filter_by(make_name="Hitashi").first()

        # Creating Model data and inserting them in the Model table based on their make id
        if db.query(Model).count() == 0:
            models = [
                Model(model_name="WIN100", make_id=macroSoft.id),
                Model(model_name="WIN200", make_id=macroSoft.id),
                Model(model_name="UVI100", make_id=hitashi.id),
                Model(model_name="M100", make_id=mocha.id)
            ]
            db.add_all(models)
            db.commit()

        #print(" Master data seeded successfully")

    except Exception as e:
        db.rollback()
        #print(" Seeding failed:", e)

    finally:
        db.close()