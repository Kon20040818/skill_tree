
from fastapi import FastAPI
from app.controllers import user_controller, skill_controller
from app.core.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SkillGraph API", version="0.1.0")

app.include_router(user_controller.router, prefix="/api/users", tags=["users"])
app.include_router(skill_controller.router, prefix="/api/skills", tags=["skills"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SkillGraph API"}
