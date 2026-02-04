
def test_create_user(client):
    response = client.post(
        "/api/users/",
        json={"email": "test@example.com", "name": "Test User", "password": "password123"}
    )
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_create_roadmap(client):
    # First get the user (assumed created in previous test or we create new one if tests were isolated per function, 
    # but scope="module" so we reuse state unless we clean up. 
    # Let's rely on state for this simple sequence or create new.)
    
    # Create user for this test to be safe
    client.post(
        "/api/users/",
        json={"email": "roadmap_user@example.com", "name": "Roadmap User", "password": "password123"}
    )
    
    # Get user id
    # (In a real app we'd login and get token, here strictly following requirements "minimum structure")
    # We cheat a bit and know ID is likely 2, or we search.
    # Let's just use the response from creation if we can, but we didn't save it.
    # Let's fetch it.
    # Actually, let's just make the test self-contained.
    
    res = client.post(
        "/api/users/",
        json={"email": "roadmap_owner@example.com", "name": "Roadmap Owner", "password": "password123"}
    )
    user_id = res.json()["id"]

    # Create Roadmap
    response = client.post(
        f"/api/skills/roadmaps/{user_id}",
        json={"target_goal": "Python Mastery"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["target_goal"] == "Python Mastery"
    assert data["user_id"] == user_id

    # Verify Skills generated (Mock AI)
    skills_res = client.get("/api/skills/")
    assert skills_res.status_code == 200
    skills = skills_res.json()
    
    # Expect Root + 3 steps = 4 skills
    # (Note: Previous tests might have added none? Wait, scope is module, so DB is shared)
    assert len(skills) >= 4
    
    # Check for specific skill
    assert any(s["name"] == "Python Mastery" for s in skills)
    assert any("Step 1" in s["name"] for s in skills)

def test_read_user_not_found(client):
    response = client.get("/api/users/9999")
    assert response.status_code == 404
