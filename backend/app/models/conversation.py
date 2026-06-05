"""
会话模型
"""
from sqlalchemy import Column, BigInteger, String, Integer, DateTime, func, JSON
from sqlalchemy.sql.sqltypes import Enum as SQLEnum
from sqlalchemy import ForeignKey

from app.core.database import Base


class Conversation(Base):
    """会话模型"""
    __tablename__ = "conversations"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="会话ID")
    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, comment="用户ID")
    agent_id = Column(BigInteger, ForeignKey("agents.id", ondelete="SET NULL"), nullable=True, comment="关联的Agent ID")
    title = Column(String(255), default="新对话", nullable=False, comment="对话标题")
    status = Column(
        SQLEnum("active", "archived", "deleted", name="conversation_status_enum"),
        default="active",
        nullable=False,
        comment="状态"
    )
    context_rounds = Column(Integer, default=10, nullable=False, comment="上下文轮数")
    meta_data = Column(JSON, nullable=True, comment="元数据")
    created_at = Column(DateTime, default=func.now(), nullable=False, comment="创建时间")
    updated_at = Column(
        DateTime,
        default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="更新时间"
    )

    def __repr__(self):
        return f"<Conversation(id={self.id}, user_id={self.user_id}, title={self.title})>"