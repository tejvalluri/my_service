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

@router.delete("/{user_id}")
def delete_user(user_id: int):
    fake_users = [user for user in fake_users if user["id"] != user_id]
    return {"message": "User deleted"}

@router.delete("/")
def delete_all_users():
    fake_users.clear()
    return {"message": "All users deleted"}
