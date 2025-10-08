from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

fake_users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"}
]

@router.get("/")
def get_users():
    return fake_users

@router.get("/{user_id}")
def get_user(user_id: int):
    user = next((u for u in fake_users if u["id"] == user_id), None)
    return user or {"error": "User not found"}

@router.post("/")
def create_user(user: dict):
    fake_users.append(user)
    return user

@router.put("/{user_id}")
def update_user(user_id: int, user: dict):
    user = next((u for u in fake_users if u["id"] == user_id), None)
    if user:
        user.update(user)
        return user
    return {"error": "User not found"}
