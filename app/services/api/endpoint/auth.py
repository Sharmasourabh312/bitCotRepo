from fastapi import APIRouter
from app.models.user import Users

router = APIRouter()

@router.post("/register")
async def register(user: Users):
    return {"message": "User registered successfully"}

@router.post("/login")
async def login(user: Users):
    return {"message": "User logged in successfully"}

