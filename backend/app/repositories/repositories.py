
from sqlalchemy.orm import Session
from .base import BaseRepository
from app.models.models import User, Skill, Roadmap

class UserRepository(BaseRepository[User]):
    def __init__(self, db: Session):
        super().__init__(User, db)

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

class SkillRepository(BaseRepository[Skill]):
    def __init__(self, db: Session):
        super().__init__(Skill, db)
    
    def get_roots(self):
        return self.db.query(Skill).filter(Skill.parent_id == None).all()

class RoadmapRepository(BaseRepository[Roadmap]):
    def __init__(self, db: Session):
        super().__init__(Roadmap, db)
    
    def get_by_user(self, user_id: int):
        return self.db.query(Roadmap).filter(Roadmap.user_id == user_id).all()
