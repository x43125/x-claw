"""
Agent模型
"""
from sqlalchemy import Column, BigInteger, String, DateTime, func, JSON, Boolean
from sqlalchemy.sql.sqltypes import Enum as SQLEnum
from sqlalchemy import ForeignKey

from app.core.database import Base


class Agent(Base):
    """Agent模型"""
    __tablename__ = "agents"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="Agent ID")
    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, comment="创建者ID")
    name = Column(String(100), nullable=False, comment="Agent名称")
    description = Column(String, nullable=True, comment="Agent描述")
    type = Column(
        SQLEnum("general", "assistant", "specialist", "tool", name="agent_type_enum"),
        default="general",
        nullable=False,
        comment="Agent类型"
    )
    parent_id = Column(BigInteger, ForeignKey("agents.id", ondelete="SET NULL"), nullable=True, comment="父Agent ID（层级式）")
    system_prompt = Column(String, nullable=True, comment="系统提示词")
    config = Column(JSON, nullable=True, comment="Agent配置（温度、最大token等）")
    skills = Column(JSON, nullable=True, comment="关联的Skill列表")
    is_public = Column(Boolean, default=False, nullable=False, comment="是否公开")
    status = Column(
        SQLEnum("active", "inactive", name="agent_status_enum"),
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

    def __repr__(self):
        return f"<Agent(id={self.id}, name={self.name}, type={self.type})>"