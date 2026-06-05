"""
消息模型
"""
from sqlalchemy import Column, BigInteger, String, DateTime, func, JSON
from sqlalchemy.sql.sqltypes import Enum as SQLEnum
from sqlalchemy import ForeignKey

from app.core.database import Base


class Message(Base):
    """消息模型"""
    __tablename__ = "messages"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="消息ID")
    conversation_id = Column(
        BigInteger,
        ForeignKey("conversations.id", ondelete="CASCADE"),
        nullable=False,
        comment="会话ID"
    )
    role = Column(
        SQLEnum("user", "assistant", "system", name="message_role_enum"),
        nullable=False,
        comment="角色"
    )
    content = Column(String, nullable=False, comment="消息内容")
    message_type = Column(
        SQLEnum("text", "image", "file", "code", "system", name="message_type_enum"),
        default="text",
        nullable=False,
        comment="消息类型"
    )
    meta_data = Column(JSON, nullable=True, comment="元数据（token使用量等）")
    created_at = Column(DateTime, default=func.now(), nullable=False, comment="创建时间")

    def __repr__(self):
        return f"<Message(id={self.id}, conversation_id={self.conversation_id}, role={self.role})>"