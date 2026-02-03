from fastapi import APIRouter, HTTPException, status
from datetime import timedelta
from schemas.auth import UserLogin, UserSignup, Token, UserResponse
from utils.auth import authenticate_user, create_access_token, get_user, ACCESS_TOKEN_EXPIRE_MINUTES, HARDCODED_USERS

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=Token)
def login(user_data: UserLogin):
    """Login with hardcoded credentials"""
    user = authenticate_user(user_data.email, user_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["email"]}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "email": user["email"],
            "name": user["name"]
        }
    }

@router.post("/signup", response_model=Token)
def signup(user_data: UserSignup):
    """Signup - just validates that email is not already in hardcoded users"""
    if user_data.email in HARDCODED_USERS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered. Use hardcoded accounts: user@test.com / password123 or admin@test.com / admin123"
        )
    
    # For demo purposes, return error message with valid credentials
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Signup disabled. Please use hardcoded accounts: user@test.com / password123 or admin@test.com / admin123"
    )

@router.get("/me", response_model=UserResponse)
def get_current_user(token: str):
    """Get current user from token"""
    from utils.auth import verify_token
    
    email = verify_token(token)
    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    
    user = get_user(email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return {
        "id": user["id"],
        "email": user["email"],
        "name": user["name"]
    }
