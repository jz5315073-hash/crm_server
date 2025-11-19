from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])

@router.get("/hello")
def hello_report():
    return {"message": "Hello from Reports Plugin"}