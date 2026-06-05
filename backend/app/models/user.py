"""
用户模型
"""
from sqlalchemy import Column, BigInteger, String, Enum, DateTime, func
from sqlalchemy.sql.sqltypes import Enum as SQLEnum
from datetime import datetime

from app.core.database import Base


class User(Base):
    """用户模型"""
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="用户ID")
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    email = Column(String(100), unique=True, nullable=False, comment="邮箱")
    password_hash = Column(String(255), nullable=False, comment="密码哈希")
    role = Column(
        SQLEnum("admin", "user", name="user_role_enum"),
        default="user",
        nullable=False,
        comment="角色"
    )
    status = Column(
        SQLEnum("active", "inactive", "suspended", name="user_status_enum"),
        default="active",
        nullable=False,
        comment="状态"
    )
    created_at = Column(DateTime, default=func.now(), nullable=False, comment="创建时间")
    updated_at = Column(
        DateTime,
        default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="更新时间"
    )
    last_login_at = Column(DateTime, nullable=True, comment="最后登录时间")

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username}, email={self.email})>"