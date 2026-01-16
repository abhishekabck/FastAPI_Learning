from typing import Annotated
from ..database import SessionLocal
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from .auth import get_current_user, bcrypt_context
from pydantic import BaseModel, Field
from ..models import Users
from starlette import status


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ChangePasswordRequest(BaseModel):
    password: str
    new_password: str = Field(min_length=6)


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Login In First.")
    user_model = db.query(Users).filter(Users.id == user.get("id")).first()
    if user_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User Not Found")
    del user_model.hashed_password
    return user_model


@router.put("/password", status_code=status.HTTP_200_OK)
async def change_password(user: user_dependency, db: db_dependency, request: ChangePasswordRequest):
    if user is None or bcrypt_context.verify(request.password, user.get("hashed_password")):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized.")
    user_model = db.query(Users).filter(Users.id == user.get("id")).first()
    user_model.hashed_password = bcrypt_context.hash(request.new_password)
    db.add(user_model)
    db.commit()

@router.put("/update-phone/{new_phone}", status_code = status.HTTP_201_CREATED)
async def update_phone_number(user: user_dependency,
                              db: db_dependency, new_phone: int = Path(gt=0)):
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    new_phone_number = str(new_phone)
    # validation of phone number logic
    user_model = db.query(Users).filter(Users.id == user.get("id")).first()
    user_model.phone_number = new_phone_number
    db.add(user_model)
    db.commit()
