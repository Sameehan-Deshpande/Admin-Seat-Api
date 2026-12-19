from typing import Annotated
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from new_folder.database import SessionDep
from new_folder.security import decode_access_tokens
from new_folder.models import Admins
from sqlalchemy import select

bearer_scheme = HTTPBearer()

def get_admin_member(session:SessionDep, credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer_scheme)]):
   
    try:
        payload=decode_access_tokens(credentials.credentials)
    except Exception:
        raise HTTPException(status_code=401,detail="Invalid token")
    if not payload or payload.get("role") != "admin":
        raise HTTPException(status_code=401,detail="Invalid token or role")
    
    raw_id=payload.get("id")
    if raw_id is None:
        raise HTTPException(status_code=401,detail="Invalid token")
    try:
        admin_id=int(raw_id)
    except ValueError:
        raise HTTPException(status_code=401,detail="Invalid token")
    statement=session.scalar(select(Admins).where(Admins.id==admin_id))
    if not statement:
        raise HTTPException(status_code=404,detail="Admin not found")
    return statement
    
    
    
AdminDep=Annotated[Admins,Depends(get_admin_member)]

