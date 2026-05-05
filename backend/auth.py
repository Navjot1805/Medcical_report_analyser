# from passlib.context import CryptContext
# from jose import JWTError, jwt
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from datetime import datetime, timedelta
# from pydantic import BaseModel
# import os

# # ---------------- CONFIG ----------------
# SECRET_KEY = os.getenv("SECRET_KEY", "test_secret")
# ALGORITHM = os.getenv("ALGORITHM", "HS256")
# ACCESS_TOKEN_EXPIRE_MINUTES = 30

# # ---------------- PASSWORD HASHING ----------------
# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     deprecated="auto"
# )

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# # ---------------- PASSWORD UTILS ----------------
# def hash_password(password: str):
#     return pwd_context.hash(password)


# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)

# def get_password_hash(password):
#     return pwd_context.hash(password)



# # ---------------- MODELS ----------------
# class Token(BaseModel):
#     access_token: str
#     token_type: str


# class TokenData(BaseModel):
#     username: str | None = None


# class User(BaseModel):
#     username: str


# class UserInDB(User):
#     hashed_password: str
#     disabled: bool = False


# # ---------------- FAKE DB ----------------
# # IMPORTANT: do NOT hash at import time in real DB
# db = {
#     "alice": {
#         "username": "alice",
#         "hashed_password": "$2b$12$R.y4gvyw5fEle8Mv05gtyeVoTlpYupCo6TGL3kFI4NvZqbjI9eMZC",
#         "disabled": False
#     }
# }


# # ---------------- USER FUNCTIONS ----------------
# def get_user(db, username: str):
#     user = db.get(username)
#     if user:
#         return UserInDB(**user)
#     return None


# def authenticate_user(db, username: str, password: str):
#     user = get_user(db, username)

#     if not user:
#         return None

#     if not verify_password(password, user.hashed_password):
#         return None

#     return user


# # ---------------- JWT TOKEN ----------------
# def create_access_token(data: dict, expires_delta: timedelta | None = None):
#     to_encode = data.copy()

#     expire = datetime.utcnow() + (
#         expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     to_encode.update({"exp": expire})

#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# # ---------------- CURRENT USER ----------------
# def get_current_user(token: str = Depends(oauth2_scheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username = payload.get("sub")

#         if username is None:
#             raise credentials_exception

#         token_data = TokenData(username=username)

#     except JWTError:
#         raise credentials_exception

#     user = get_user(fake_db, token_data.username)

#     if user is None:
#         raise credentials_exception

#     return user


# # ---------------- ACTIVE USER ----------------
# def get_current_active_user(current_user: User = Depends(get_current_user)):
#     if current_user.disabled:
#         raise HTTPException(
#             status_code=400,
#             detail="Inactive user"
#         )

#     return current_user


# pwd  = get_password_hash("1234")
# print(pwd)



# from passlib.context import CryptContext
# from jose import JWTError, jwt
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from datetime import datetime, timedelta
# from pydantic import BaseModel
# import os

# # ---------------- CONFIG ----------------
# SECRET_KEY = os.getenv("SECRET_KEY", "test_secret")
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30

# # ---------------- PASSWORD ----------------
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# def hash_password(password: str):
#     return pwd_context.hash(password)


# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)


# # ---------------- MODELS ----------------
# class Token(BaseModel):
#     access_token: str
#     token_type: str


# class TokenData(BaseModel):
#     username: str | None = None


# class User(BaseModel):
#     username: str


# class UserInDB(User):
#     hashed_password: str
#     disabled: bool = False


# # ---------------- FAKE DB ----------------
# fake_db = {
#     "alice": {
#         "username": "alice",
#         "hashed_password": pwd_context.hash("secret123"),
#         "disabled": False
#     }
# }


# # ---------------- USER HELPERS ----------------
# def get_user(username: str):
#     user = fake_db.get(username)
#     if user:
#         return UserInDB(**user)
#     return None


# def authenticate_user(username: str, password: str):
#     user = get_user(username)

#     if not user:
#         return None

#     if not verify_password(password, user.hashed_password):
#         return None

#     return user


# # ---------------- TOKEN ----------------
# def create_access_token(data: dict, expires_delta: timedelta | None = None):
#     to_encode = data.copy()

#     expire = datetime.utcnow() + (
#         expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     )

#     to_encode.update({"exp": expire})

#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# # ---------------- CURRENT USER ----------------
# def get_current_user(token: str = Depends(oauth2_scheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username = payload.get("sub")

#         if username is None:
#             raise credentials_exception

#     except JWTError:
#         raise credentials_exception

#     user = get_user(username)

#     if user is None:
#         raise credentials_exception

#     return user


# def get_current_active_user(current_user: User = Depends(get_current_user)):
#     if current_user.disabled:
#         raise HTTPException(status_code=400, detail="Inactive user")

#     return current_user



# from passlib.context import CryptContext
# from jose import JWTError, jwt
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from datetime import datetime, timedelta
# import os

# SECRET_KEY = os.getenv("SECRET_KEY", "test_secret")
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# # ---------------- PASSWORD ----------------
# def hash_password(password: str):
#     return pwd_context.hash(password)


# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)


# # ---------------- JWT ----------------
# def create_access_token(data: dict, expires_delta: timedelta | None = None):
#     to_encode = data.copy()

#     expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
#     to_encode.update({"exp": expire})

#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# # ---------------- CURRENT USER ----------------
# def get_current_user(token: str = Depends(oauth2_scheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username = payload.get("sub")

#         if username is None:
#             raise credentials_exception

#     except JWTError:
#         raise credentials_exception

#     return {"username": username}


from passlib.context import CryptContext
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
import os

SECRET_KEY = os.getenv("SECRET_KEY", "test_secret")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 🔴 in-memory blacklist (dev only)
blacklisted_tokens = set()


# ---------------- PASSWORD ----------------
def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain_password, hashed_password):
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except Exception:
        return False


# ---------------- JWT ----------------
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# ---------------- CURRENT USER ----------------
def get_current_user(token: str = Depends(oauth2_scheme)):

    if token in blacklisted_tokens:
        raise HTTPException(status_code=401, detail="Token logged out")

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    return {"username": username}


# ---------------- LOGOUT ----------------
def logout_user(token: str):
    blacklisted_tokens.add(token)