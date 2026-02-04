
from sqlalchemy.orm import Session
from app.repositories import SkillRepository, RoadmapRepository, UserRepository
from app.schemas.schemas import RoadmapCreate, SkillCreate, UserCreate
from app.services.ai_service import ai_service

class SkillService:
    def __init__(self, db: Session):
        self.skill_repo = SkillRepository(db)
        self.roadmap_repo = RoadmapRepository(db)
        self.user_repo = UserRepository(db)

    def create_user(self, user: UserCreate):
        # Basic password hashing would go here (omitted for speed as requested "minimum structure")
        fake_hashed_password = user.password + "notreallyhashed"
        user_dict = user.dict()
        user_dict.pop("password")
        user_dict["hashed_password"] = fake_hashed_password
        return self.user_repo.create(user_dict)

    def create_roadmap(self, user_id: int, roadmap_in: RoadmapCreate):
        # 1. Create Roadmap
        roadmap_data = roadmap_in.dict()
        roadmap_data["user_id"] = user_id
        roadmap = self.roadmap_repo.create(roadmap_data)

        # 2. Call AI to generate initial skills/steps for this roadmap
        generated_steps = ai_service.generate_steps(roadmap.target_goal)
        
        # 3. Save generated steps as Skills (simplified: all attached to root for now, or new root)
        # Creating a root skill for the goal
        root_skill = self.skill_repo.create({
            "name": roadmap.target_goal,
            "description": "Root node for " + roadmap.target_goal
        })

        for step in generated_steps:
             self.skill_repo.create({
                 "name": step["name"],
                 "description": step["description"],
                 "parent_id": root_skill.id
             })

        return roadmap

    def get_roadmaps(self, user_id: int):
        return self.roadmap_repo.get_by_user(user_id)
    
    def get_all_skills(self):
        return self.skill_repo.get_all()
