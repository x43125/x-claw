"""
认证相关API端点
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user
)
from app.models import User
from app.services.api_key_service import api_key_service

router = APIRouter()


class UserRegister(BaseModel):
    """用户注册请求"""
    username: str
    email: str
    password: str


class UserLogin(BaseModel):
    """用户登录请求"""
    username: str
    password: str


class TokenResponse(BaseModel):
    """Token响应"""
    access_token: str
    token_type: str = "bearer"
    user: dict


@router.post("/register", response_model=TokenResponse)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    """用户注册"""
    # 检查用户名是否已存在
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已存在"
        )
    
    # 检查邮箱是否已存在
    existing_email = db.query(User).filter(User.email == user_data.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="邮箱已被注册"
        )
    
    # 创建新用户
    user = User(
        username=user_data.username,
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        role="user",
        status="active",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # 生成访问令牌
    access_token = create_access_token(
        data={"sub": str(user.id), "username": user.username}
    )
    
    return TokenResponse(
        access_token=access_token,
        user={
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role
        }
    )


@router.post("/login", response_model=TokenResponse)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """用户登录"""
    # 查找用户
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 验证密码
    if not verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 检查用户状态
    if user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户已被禁用"
        )
    
    # 更新最后登录时间
    user.last_login_at = datetime.utcnow()
    db.commit()
    
    # 生成访问令牌
    access_token = create_access_token(
        data={"sub": str(user.id), "username": user.username}
    )
    
    return TokenResponse(
        access_token=access_token,
        user={
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role
        }
    )


@router.post("/logout")
async def logout():
    """用户注销"""
    return {"message": "注销成功"}


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(current_user: dict = Depends(get_current_user)):
    """刷新Token"""
    # 生成新的访问令牌
    access_token = create_access_token(
        data={"sub": str(current_user["user_id"]), "username": current_user["username"]}
    )
    
    return TokenResponse(
        access_token=access_token,
        user=current_user
    )


class APIKeyRequest(BaseModel):
    """API Key配置请求"""
    provider: str  # zhipu, openai
    api_key: str
    model: str = "glm-4"


@router.post("/api-key")
async def save_api_key(
    api_key_data: APIKeyRequest,
    current_user: dict = Depends(get_current_user)
):
    """保存API Key"""
    user_id = int(current_user["user_id"])
    
    success = api_key_service.save_api_key(
        user_id=user_id,
        provider=api_key_data.provider,
        api_key=api_key_data.api_key,
        model=api_key_data.model
    )
    
    if success:
        return {"message": "API Key保存成功"}
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API Key保存失败"
        )


@router.get("/api-key")
async def get_api_key(
    provider: str,
    current_user: dict = Depends(get_current_user)
):
    """获取API Key"""
    user_id = int(current_user["user_id"])
    
    api_key_info = api_key_service.get_api_key(user_id, provider)
    
    if api_key_info:
        return {
            "provider": provider,
            "model": api_key_info.get("model"),
            "has_key": True,
            "api_key": "***" + api_key_info["api_key"][-4:]  # 只显示最后4位
        }
    else:
        return {
            "provider": provider,
            "has_key": False,
            "model": "glm-4" if provider == "zhipu" else "gpt-4"
        }
