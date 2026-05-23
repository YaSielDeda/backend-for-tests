from fastapi import APIRouter

router = APIRouter()

@router.get("/hello")
def hello():
    return {"message": "Hello from AWS FastAPI service"}

@router.get("/info")
def info():
    return {
        "service": "fastapi-aws-template",
        "status": "running"
    }