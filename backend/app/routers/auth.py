from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User, RoleEnum, Entrepreneur, Investor
from app.models.business import Business, Location
from app.schemas.auth import UserRegister, UserLogin, UserResponse, Token
from app.utils.security import get_password_hash, verify_password, create_access_token
from app.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=Token)
def register(data: UserRegister, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exists."
        )

    user = User(
        email=data.email,
        hashed_password=get_password_hash(data.password),
        full_name=data.full_name,
        phone=data.phone,
        role=data.role,
        is_active=True,
        is_verified=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    biz_id = None
    if data.role == RoleEnum.ENTREPRENEUR:
        ent = Entrepreneur(
            user_id=user.id,
            village=data.village or "Thanjavur",
            district=data.district or "Thanjavur",
            state=data.state or "Tamil Nadu",
            primary_category=data.category or "Agriculture"
        )
        db.add(ent)
        db.commit()
        db.refresh(ent)

        # Create business record
        loc = Location(
            village=data.village or "Thanjavur",
            district=data.district or "Thanjavur",
            state=data.state or "Tamil Nadu",
            latitude=10.7867,
            longitude=79.1378
        )
        db.add(loc)
        db.commit()
        db.refresh(loc)

        biz = Business(
            entrepreneur_id=ent.id,
            location_id=loc.id,
            name=data.business_name or f"{data.full_name}'s Enterprise",
            category=data.category or "Agriculture",
            stage="Early Growth",
            health_score=85.0
        )
        db.add(biz)
        db.commit()
        db.refresh(biz)
        biz_id = biz.id

    elif data.role == RoleEnum.INVESTOR:
        inv = Investor(
            user_id=user.id,
            organization_name=f"{data.full_name} Rural Capital",
            investment_budget=1000000.0
        )
        db.add(inv)
        db.commit()

    token_str = create_access_token({
        "sub": user.email,
        "user_id": user.id,
        "role": user.role.value
    })

    return Token(
        access_token=token_str,
        token_type="bearer",
        role=user.role.value,
        user_id=user.id,
        full_name=user.full_name,
        email=user.email,
        business_id=biz_id
    )

@router.post("/login", response_model=Token)
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    biz_id = None
    if user.entrepreneur_profile and user.entrepreneur_profile.businesses:
        biz_id = user.entrepreneur_profile.businesses[0].id

    token_str = create_access_token({
        "sub": user.email,
        "user_id": user.id,
        "role": user.role.value
    })

    return Token(
        access_token=token_str,
        token_type="bearer",
        role=user.role.value,
        user_id=user.id,
        full_name=user.full_name,
        email=user.email,
        business_id=biz_id
    )

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    biz_id = None
    biz_name = None
    if current_user.entrepreneur_profile and current_user.entrepreneur_profile.businesses:
        b = current_user.entrepreneur_profile.businesses[0]
        biz_id = b.id
        biz_name = b.name

    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        full_name=current_user.full_name,
        phone=current_user.phone,
        role=current_user.role,
        is_active=current_user.is_active,
        is_verified=current_user.is_verified,
        preferred_language=current_user.preferred_language,
        created_at=current_user.created_at,
        business_id=biz_id,
        business_name=biz_name
    )

@router.post("/logout")
def logout():
    return {"message": "Logged out successfully"}
