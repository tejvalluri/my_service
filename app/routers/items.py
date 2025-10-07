from fastapi import APIRouter

router = APIRouter(prefix="/items", tags=["items"])

fake_items = [
    {"id": 1, "name": "Laptop", "price": 1000},
    {"id": 2, "name": "Phone", "price": 500}
]

@router.get("/")
def list_items():
    return fake_items

@router.get("/{item_id}")
def get_item(item_id: int):
    item = next((i for i in fake_items if i["id"] == item_id), None)
    return item or {"error": "Item not found"}
