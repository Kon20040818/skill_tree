
from typing import List

class AIService:
    """
    Mock AI Service for SkillGraph.
    In a real implementation, this would call OpenAI or Gemini API.
    """
    def generate_steps(self, goal: str) -> List[dict]:
        # Mock response based on the goal
        return [
            {"name": f"{goal} - Step 1: Basics", "description": "Learn the fundamentals."},
            {"name": f"{goal} - Step 2: Intermediate", "description": "Build simple projects."},
            {"name": f"{goal} - Step 3: Advanced", "description": "Master complex concepts."}
        ]

ai_service = AIService()
