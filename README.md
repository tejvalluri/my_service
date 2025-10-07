# My Service

A simple FastAPI service exposing `/users` and `/items` endpoints.

## Run locally
```bash
uvicorn app.main:app --reload
```

## Run with Docker
```bash
docker build -t my_service .
docker run -p 8000:8000 my_service
```
