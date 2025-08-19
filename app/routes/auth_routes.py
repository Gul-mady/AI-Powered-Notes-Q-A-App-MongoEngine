from fastapi import APIRouter
from app.models.auth_model import User, LoginRequest, TokenResponse
from app.services.auth_service import signup_user, login_user


router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])

@router.post("/signup")
async def signupUser(user: User):
    return await signup_user(user)

@router.post("/login", response_model=TokenResponse)
async def loginUser(payload: LoginRequest):
    return await login_user(payload)