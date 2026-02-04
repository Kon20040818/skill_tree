
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.schemas import User, UserCreate
from app.services.skill_service import SkillService

router = APIRouter()

def get_skill_service(db: Session = Depends(get_db)):
    return SkillService(db)

@router.post("/", response_model=User)
def create_user(user: UserCreate, service: SkillService = Depends(get_skill_service)):
    db_user = service.user_repo.get_by_email(user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return service.create_user(user)

@router.get("/{user_id}", response_model=User)
def read_user(user_id: int, service: SkillService = Depends(get_skill_service)):
    db_user = service.user_repo.get(user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
