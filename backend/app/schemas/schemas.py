
from typing import List, Optional
from pydantic import BaseModel
from app.models.models import RoadmapStatus

# User Schemas
class UserBase(BaseModel):
    email: str
    name: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    roadmaps: List['Roadmap'] = []

    class Config:
        from_attributes = True

# Skill Schemas
class SkillBase(BaseModel):
    name: str
    description: Optional[str] = None
    parent_id: Optional[int] = None

class SkillCreate(SkillBase):
    pass

class Skill(SkillBase):
    id: int
    children: List['Skill'] = []

    class Config:
        from_attributes = True

# Roadmap Schemas
class RoadmapBase(BaseModel):
    target_goal: str
    status: RoadmapStatus = RoadmapStatus.ACTIVE

class RoadmapCreate(RoadmapBase):
    pass

class Roadmap(RoadmapBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# Resolve forward references
User.model_rebuild()
Skill.model_rebuild()
