from fastapi import Depends, FastAPI, HTTPException, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.config import settings
from app.database import get_db
from app.models import User
from app.schemas import HealthResponse, LoginRequest, RegisterRequest, UserResponse
from app.security import create_access_token, hash_password, verify_password
from app.dependencies import get_current_user

limiter = Limiter(key_func=get_remote_address, default_limits=[f"{settings.rate_limit_per_minute}/minute"])
app = FastAPI(
    title="Swasthya Saathi API",
    version="0.2.0",
    description="Foundation API. No official scheme guidance is loaded.",
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type"],
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
@limiter.limit("30/minute")
def health(request: Request, db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception:
        db_status = "unavailable"
    return {"status": "ok", "service": "swasthya-saathi-api", "database": db_status}


@app.post("/auth/register", response_model=UserResponse, status_code=201, tags=["auth"])
@limiter.limit("5/minute")
def register(payload: RegisterRequest, request: Request, response: Response, db: Session = Depends(get_db)):
    email = payload.email.lower()
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=409, detail="Account already exists")
    user = User(email=email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    response.set_cookie(
        "ss_access",
        create_access_token(str(user.id)),
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        max_age=settings.access_token_minutes * 60,
        path="/",
    )
    return user


@app.post("/auth/login", response_model=UserResponse, tags=["auth"])
@limiter.limit("5/minute")
def login(payload: LoginRequest, request: Request, response: Response, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email.lower()).first()
    if not user or not verify_password(payload.password, user.password_hash) or not user.is_active:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    response.set_cookie(
        "ss_access",
        create_access_token(str(user.id)),
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        max_age=settings.access_token_minutes * 60,
        path="/",
    )
    return user


@app.post("/auth/logout", status_code=204, tags=["auth"])
def logout(response: Response):
    response.delete_cookie("ss_access", httponly=True, secure=settings.cookie_secure, samesite="lax", path="/")
    return response


@app.get("/auth/me", response_model=UserResponse, tags=["auth"])
def me(user: User = Depends(get_current_user)):
    return user


@app.get("/content/status", tags=["content"])
def content_status():
    return {
        "status": "not_available",
        "message": "Official scheme information is not available until organiser-approved source material is added.",
        "scheme_claims_loaded": False,
    }
