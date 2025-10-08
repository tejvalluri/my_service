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

@router.get("/multiple")
def get_multiple_items(item_ids: list[int]):
    items = [item for item in fake_items if item["id"] in item_ids]
    return items or {"error": "Items not found"}

@router.post("/")
def create_item(item: dict):
    fake_items.append(item)
    return item

@router.put("/{item_id}")
def update_item(item_id: int, item: dict):
    item = next((i for i in fake_items if i["id"] == item_id), None)
    if item:
        item.update(item)
        return item
    return {"error": "Item not found"}

@router.delete("/{item_id}")
def delete_item(item_id: int):
    fake_items = [item for item in fake_items if item["id"] != item_id]
    return {"message": "Item deleted"}

@router.delete("/")
def delete_all_items():
    fake_items.clear()
    return {"message": "All items deleted"}

@router.post("/multiple")
def create_multiple_items(items: list[dict]):
    fake_items.extend(items)
    return items
    
@router.delete("/multiple")
def delete_multiple_items(item_ids: list[int]):
    fake_items = [item for item in fake_items if item["id"] not in item_ids]
    return {"message": "Items deleted"}