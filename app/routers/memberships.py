from fastapi import APIRouter

router = APIRouter(prefix="/memberships", tags=["memberships"])

fake_memberships = [
    {"id": 1, "name": "Membership 1"},
    {"id": 2, "name": "Membership 2"}
]

@router.get("/")
def get_memberships():
    return fake_memberships

@router.get("/{membership_id}")
def get_membership(membership_id: int):
    membership = next((m for m in fake_memberships if m["id"] == membership_id), None)
    return membership or {"error": "Membership not found"}

@router.post("/")
def create_membership(membership: dict):
    fake_memberships.append(membership)
    return membership

