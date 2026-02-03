from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional

# Hardcoded users database
HARDCODED_USERS = {
    "user@test.com": {
        "id": 1,
        "email": "user@test.com",
        "name": "Test User",
        "password": "password123"
    },
    "admin@test.com": {
        "id": 2,
        "email": "admin@test.com",
        "name": "Admin User",
        "password": "admin123"
    }
}

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ⚠️ SECURITY WARNING: This is a demo secret key for development only!
# In production, use a strong secret key from environment variables:
# SECRET_KEY = os.getenv("SECRET_KEY")
# Generate a secure key with: openssl rand -hex 32
SECRET_KEY = "demo-secret-key-for-development-only-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def verify_password(plain_password: str, email: str) -> bool:
    """Verify password against hardcoded users"""
    user = HARDCODED_USERS.get(email)
    if not user:
        return False
    return plain_password == user["password"]

def get_user(email: str):
    """Get user from hardcoded database"""
    return HARDCODED_USERS.get(email)

def authenticate_user(email: str, password: str):
    """Authenticate user with hardcoded credentials"""
    user = get_user(email)
    if not user:
        return False
    if not verify_password(password, email):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    """Verify JWT token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            return None
        return email
    except JWTError:
        return None
