"""
消息管理相关API端点
"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

router = APIRouter()


class MessageCreate(BaseModel):
    """发送消息请求"""
    content: str
    message_type: str = "text"


@router.post("/{conversation_id}/messages")
async def send_message(conversation_id: int, message_data: MessageCreate):
    """发送消息"""
    # TODO: 实现发送消息逻辑
    return {"message": "发送消息功能待实现"}


@router.get("/{conversation_id}/messages")
async def get_messages(conversation_id: int):
    """获取消息历史"""
    # TODO: 实现获取消息历史逻辑
    return {"message": "获取消息历史功能待实现"}