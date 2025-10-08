from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

fake_users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"}
]

fake_memberships = [
    {"id": 1, "user_id": 1, "name": "Membership 1"},
    {"id": 2, "user_id": 2, "name": "Membership 2"}
]

fake_items = [
    {"id": 1, "user_id": 1, "name": "Item 1"},
    {"id": 2, "user_id": 2, "name": "Item 2"}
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

@router.get("/{user_id}/memberships")
def get_user_memberships(user_id: int):
    return {"memberships": [membership for membership in fake_memberships if membership["user_id"] == user_id]}

@router.post("/{user_id}/memberships")
def create_user_membership(user_id: int, membership: dict):
    fake_memberships.append(membership)
    return membership

@router.put("/{user_id}/memberships/{membership_id}")
def update_user_membership(user_id: int, membership_id: int, membership: dict):
    membership = next((m for m in fake_memberships if m["id"] == membership_id), None)
    if membership:
        membership.update(membership)
        return membership
    return {"error": "Membership not found"}

@router.delete("/{user_id}/memberships/{membership_id}")
def delete_user_membership(user_id: int, membership_id: int):
    fake_memberships = [membership for membership in fake_memberships if membership["id"] != membership_id]
    return {"message": "Membership deleted"}

@router.delete("/{user_id}/memberships")
def delete_all_user_memberships(user_id: int):
    fake_memberships = [membership for membership in fake_memberships if membership["user_id"] != user_id]
    return {"message": "All memberships deleted"}