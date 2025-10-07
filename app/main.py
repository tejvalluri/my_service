from fastapi import FastAPI
from app.routers import users, items

app = FastAPI(title="My Service", version="1.0.0")

app.include_router(users.router)
app.include_router(items.router)

@app.get("/")
def root():
    return {"message": "Service is running"}
