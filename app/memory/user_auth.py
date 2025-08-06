# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel, EmailStr
# from passlib.context import CryptContext
# from jose import jwt
# from datetime import datetime, timedelta
# from app.db.mongo_clients import db

# router = APIRouter()

# from dotenv import load_dotenv
# import os

# load_dotenv()

# SECRET_KEY = os.getenv("SECRET_KEY")
# ALGORITHM = os.getenv("ALGORITHM")
# ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# class User(BaseModel):
#     email: EmailStr
#     password: str

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# @router.post("/register")
# def register(user: User):
#     if db.users.find_one({"email": user.email}):
#         raise HTTPException(status_code=400, detail="Email already registered")

#     hashed_pw = pwd_context.hash(user.password)
#     db.users.insert_one({"email": user.email, "password": hashed_pw})
#     return {"message": "User registered successfully"}

# @router.post("/login")
# def login(user: User):
#     user_in_db = db.users.find_one({"email": user.email})
#     if not user_in_db or not pwd_context.verify(user.password, user_in_db["password"]):
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     access_token = create_access_token({"sub": user.email})
#     return {"access_token": access_token}


# from fastapi import APIRouter, HTTPException, Depends, status
# from fastapi.security import OAuth2PasswordBearer
# from pydantic import BaseModel, EmailStr
# from passlib.context import CryptContext
# from jose import JWTError, jwt
# from datetime import datetime, timedelta
# from dotenv import load_dotenv
# import os

# from app.db.mongo_clients import db  # Your MongoDB connection

# load_dotenv()

# router = APIRouter()

# # JWT config
# SECRET_KEY = os.getenv("SECRET_KEY")
# ALGORITHM = os.getenv("ALGORITHM")
# ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# from fastapi import Request




# # -------------------------------
# # Models
# # -------------------------------
# class User(BaseModel):
#     email: EmailStr
#     password: str

# class TokenData(BaseModel):
#     email: EmailStr


# # -------------------------------
# # Helper functions
# # -------------------------------
# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)


# # -------------------------------
# # Auth routes
# # -------------------------------
# @router.post("/register")
# def register(user: User):
#     if db.users.find_one({"email": user.email}):
#         raise HTTPException(status_code=400, detail="Email already registered")

#     hashed_pw = pwd_context.hash(user.password)
#     db.users.insert_one({"email": user.email, "password": hashed_pw})
#     return {"message": "User registered successfully"}


# @router.post("/login")
# def login(user: User):
#     user_in_db = db.users.find_one({"email": user.email})
#     if not user_in_db or not verify_password(user.password, user_in_db["password"]):
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     access_token = create_access_token({"sub": user.email})
#     return {
#         "access_token": access_token,
#         "token_type": "bearer"
#     }


# # -------------------------------
# # Dependency to get current user
# # -------------------------------
# from fastapi import Request

# def get_current_user(request: Request):
#     auth_header = request.headers.get("Authorization")
#     if not auth_header or not auth_header.startswith("Bearer "):
#         raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

#     token = auth_header.split(" ")[1]  # Extract token after "Bearer"

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email: str = payload.get("sub")
#         if email is None:
#             raise HTTPException(status_code=401, detail="Invalid token payload")
#         return email
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid or expired token")






# app/memory/user_auth.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from app.db.mongo_clients import db
from app.memory.fake_sessions import fake_session_store

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
def register(user: User):
    if db.users.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already exists")
    hashed_pw = pwd_context.hash(user.password)
    db.users.insert_one({"email": user.email, "password": hashed_pw})
    return {"message": "User registered"}

from bson import ObjectId

@router.post("/login")
def login(user: User):
    user_in_db = db.users.find_one({"email": user.email})
    if not user_in_db or not pwd_context.verify(user.password, user_in_db["password"]):
        raise HTTPException(status_code=401, detail="Invalid login")
    
    # Simulate session
    fake_session_store["current_user"] = user.email

    # ✅ Return user_id
    return {
        "message": f"Welcome, {user.email}!",
        "user_id": str(user_in_db["_id"])  # Convert ObjectId to string
    }

@router.post("/logout")
def logout():
    fake_session_store.pop("current_user", None)
    return {"message": "Logged out"}
