from fastapi import FastAPI
from app.seed.init_data import seed_master_data
from app.controllers import tools_controller as tool, tools_production_controller as production, tools_performance_controller as performance, make_controller as make, model_contrller as model
from app.middleware.exception_handler import add_exception_handlers

app = FastAPI()

# On start up this function is going to seed some model and make data into database
@app.on_event("startup")
def startup_event():
    seed_master_data()

# Function to handle the expceptions 
add_exception_handlers(app)

# Included all the routes for this app here 
app.include_router(tool.router)
app.include_router(production.router)
app.include_router(performance.router)
app.include_router(make.router)
app.include_router(model.router)