from fastapi import FastAPI
from . import models
from .database import engine
from .routers import user

# Initialize Database Tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Register the Router
app.include_router(user.router)

@app.get("/")
def root():
    return {"message": "Server is running"}
