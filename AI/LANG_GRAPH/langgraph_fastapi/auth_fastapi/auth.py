from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
load_dotenv()

ALGORITHM = "HS256"
SECRET_KEY = os.getenv("JWT_SECRET_KEY")
password_hash = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# Demo user database.
# In a real application, retrieve users from PostgreSQL.
fake_users_db = {
    "arun": {
        "user_id": "user_101",
        "username": "arun",
        "hashed_password": password_hash.hash("123456789")
    }
}


def create_access_token(data: dict):

    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    payload.update({"exp": expire})

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def authenticate_user(username, password):

    user = fake_users_db.get(username)

    if not user:
        return None

    if not password_hash.verify(
        password,
        user["hashed_password"]
    ):
        return None

    return user

def get_current_user(token: str = Depends(oauth2_scheme)):
    
    print(token,"token")

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        user = fake_users_db.get(username)

        if user is None:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )

        return user

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )