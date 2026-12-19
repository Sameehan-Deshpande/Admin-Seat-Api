from new_folder.security import create_access_token, verify_password,hash_password
from new_folder.database import SessionDep
from fastapi import APIRouter, Depends, HTTPException
from new_folder.models import Admins
from sqlalchemy import select
from new_folder.schema import AdminAuthRead,AdminCreate,AdminLogin,Token

router=APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register",response_model=AdminAuthRead)
def create_new_admin(session:SessionDep,admin:AdminCreate):
    statement=session.scalar(select(Admins).where(Admins.phone_number==admin.phone_number))
    if statement:
        raise HTTPException(status_code=400,detail="Admin already exists")
    new_admin=Admins(
        admin_name=admin.admin_name,
        phone_number=admin.phone_number,
        admin_password=hash_password(admin.admin_password)
    )
    session.add(new_admin)
    session.commit()
    session.refresh(new_admin)
    return new_admin

@router.post("/login",response_model=Token)
def login_admin(session:SessionDep,admin:AdminLogin):
    statement=session.scalar(select(Admins).where(Admins.phone_number==admin.phone_number))
    if not statement:
        raise HTTPException(status_code=404,detail="Admin not found")
    if not verify_password(admin.admin_password,statement.admin_password):
        raise HTTPException(status_code=401,detail="Invalid login credentials")
    token=create_access_token(statement.id,"admin")
    return {"access_token": token, "token_type": "bearer"}
    