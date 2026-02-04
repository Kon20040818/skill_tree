
from sqlalchemy import Column, Integer, String, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum
from ..core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    hashed_password = Column(String)
    
    roadmaps = relationship("Roadmap", back_populates="owner")

from sqlalchemy.orm import relationship, backref
# ...

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text, nullable=True)
    parent_id = Column(Integer, ForeignKey("skills.id"), nullable=True)

    children = relationship("Skill", 
                            backref=backref("parent", remote_side=[id])
                           )

class RoadmapStatus(enum.Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"

class Roadmap(Base):
    __tablename__ = "roadmaps"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    target_goal = Column(String, index=True)
    status = Column(SQLEnum(RoadmapStatus), default=RoadmapStatus.ACTIVE)
    
    owner = relationship("User", back_populates="roadmaps")
