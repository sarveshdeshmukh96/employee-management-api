from fastapi import APIRouter
from sqlalchemy import text

from database import engine
from schemas import UserRegister, UserLogin
from auth import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Register User
@router.post("/register")
def register_user(user: UserRegister):

    with engine.connect() as connection:

        existing_user = connection.execute(
            text("SELECT * FROM users WHERE username=:username"),
            {"username": user.username}
        ).first()

        if existing_user:
            return {"message": "Username already exists"}

        hashed_password = hash_password(user.password)

        connection.execute(
            text("""
                INSERT INTO users
                (username, password)
                VALUES
                (:username, :password)
            """),
            {
                "username": user.username,
                "password": hashed_password
            }
        )

        connection.commit()

    return {"message": "User registered successfully"}


# Login User
@router.post("/login")
def login_user(user: UserLogin):

    with engine.connect() as connection:

        db_user = connection.execute(
            text("SELECT * FROM users WHERE username=:username"),
            {"username": user.username}
        ).first()

        if not db_user:
            return {"message": "Invalid username or password"}

        password_valid = verify_password(
            user.password,
            db_user.password
        )

        if not password_valid:
            return {"message": "Invalid username or password"}

        access_token = create_access_token(
            {"sub": db_user.username}
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }