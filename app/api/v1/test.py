# app/api/v1/user.py
from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

@router.get("/test")
def user_list():
    return {"users": ["张三", "李四"]}


class UserIn(BaseModel):
    username: str
    password: str

@router.post('/test')
def user_post(user: UserIn):
    

    return {'username': user.username, 'password': user.password}

