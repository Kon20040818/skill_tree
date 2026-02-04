
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.schemas import Roadmap, RoadmapCreate, Skill
from app.services.skill_service import SkillService

router = APIRouter()

def get_skill_service(db: Session = Depends(get_db)):
    return SkillService(db)

@router.post("/roadmaps/{user_id}", response_model=Roadmap)
def create_roadmap(user_id: int, roadmap: RoadmapCreate, service: SkillService = Depends(get_skill_service)):
    # Note: validation if user exists should be done here in real app
    return service.create_roadmap(user_id, roadmap)

@router.get("/roadmaps/{user_id}", response_model=List[Roadmap])
def read_roadmaps(user_id: int, service: SkillService = Depends(get_skill_service)):
    return service.get_roadmaps(user_id)

@router.get("/", response_model=List[Skill])
def read_all_skills(service: SkillService = Depends(get_skill_service)):
    return service.get_all_skills()
