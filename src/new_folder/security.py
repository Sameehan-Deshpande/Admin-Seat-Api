from datetime import timedelta
import os
from typing import Annotated
from datetime import datetime, timezone
from pwdlib import PasswordHash
from new_folder.models import Admins
import jwt
from sqlalchemy import select
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from new_folder.database import get_session,SessionDep
load_dotenv()

SECRET_KEY =os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY environment variable is not set")

ALGORITHM = "HS256"
password_hash = PasswordHash.recommended()
def hash_password(plain_password:str) -> str:
    return password_hash.hash(plain_password)

def verify_password(plain_password:str,hashed_password:str) -> bool:
    return password_hash.verify(plain_password,hashed_password)

def create_access_token(admin_id:int,role:str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    payload={
        "id":str(admin_id),
        "role":role,
        "exp":expire,
    }
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)

def decode_access_tokens(token:str) -> dict:
    return jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

