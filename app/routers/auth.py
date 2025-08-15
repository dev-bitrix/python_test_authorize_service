from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UserCreate, UserOut, UserCreds, TokenOut
from auth import hash_password, verify_password, create_access_token, create_refresh_token, decode_refresh_token

router = APIRouter()

@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    exists = db.query(User).filter(User.email == payload.email).first()
    if exists:
        raise HTTPException(status_code=409, detail="Email already registered")
    user = User(email=payload.email, full_name=payload.full_name, hashed_password=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=TokenOut)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    email = form.username
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    acess_token = create_access_token(subject=user.email)
    refresh_token = create_refresh_token(subject=user.email)
    return {"acess_token": acess_token, "tokn_type": "bearer", "refresh_token": refresh_token}

@router.post("/login-json", response_model=TokenOut)
def login_json(payload: UserCreds, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    acess_token = create_access_token(subject=user.email)
    refresh_token = create_refresh_token(subject=user.email)
    return {"acess_token": acess_token, "tokn_type": "bearer", "refresh_token": refresh_token}

@router.post("/refresh", response_model=TokenOut)
def refresh_token_endpoint(refresh_token: str, db: Session = Depends(get_db)):
    try:
        payload = decode_refresh_token(refresh_token)
        sub = payload.get("sub")
        if not sub:
            raise ValueError("No sub in refresh token")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
    user = db.query(User).filter(User.email == sub).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    acess_token = create_access_token(subject=user.email)
    new_refresh_token = create_refresh_token(subject=user.email)
    return {"acess_token": acess_token, "tokn_type": "bearer", "refresh_token": new_refresh_token}

@router.get("/me", response_model=UserOut)
def me(current=Depends(__import__("dependencies").dependencies.get_curent_user)):
    return current
