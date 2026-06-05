"""
消息管理相关API端点
"""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional
import logging
import json

from app.core.database import SessionLocal
from app.models.message import Message
from app.models.conversation import Conversation
from app.services.llm_service import get_llm_service, get_conversation_context
from app.core.security import verify_token
from app.core.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()


class MessageCreate(BaseModel):
    """发送消息请求"""
    content: str
    message_type: str = "text"
    api_key: Optional[str] = None
    provider: str = "zhipu"
    model: str = "glm-4"


class MessageResponse(BaseModel):
    """消息响应"""
    id: int
    role: str
    content: str
    message_type: str
    created_at: str
    meta_data: Optional[dict] = None


@router.post("/{conversation_id}/messages")
async def send_message(
    conversation_id: int,
    message_data: MessageCreate,
    credentials=Depends(verify_token)
):
    """发送消息并获取AI回复"""
    
    # 验证API Key
    if not message_data.api_key:
        raise HTTPException(status_code=400, detail="请提供API Key")
    
    db = SessionLocal()
    try:
        # 检查会话是否存在
        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id
        ).first()
        
        if not conversation:
            raise HTTPException(status_code=404, detail="会话不存在")
        
        # 获取用户ID（从token中）
        user_id = credentials.get("sub")
        
        # 验证会话所有权
        if conversation.user_id != user_id:
            raise HTTPException(status_code=403, detail="无权访问此会话")
        
        # 创建用户消息
        user_message = Message(
            conversation_id=conversation_id,
            role="user",
            content=message_data.content,
            message_type=message_data.message_type
        )
        db.add(user_message)
        db.commit()
        db.refresh(user_message)
        
        try:
            # 获取LLM服务
            llm_service = get_llm_service(
                provider=message_data.provider,
                api_key=message_data.api_key,
                model=message_data.model
            )
            
            # 获取对话上下文
            context = await get_conversation_context(conversation_id)
            
            # 添加当前用户消息到上下文
            context.append({
                "role": "user",
                "content": message_data.content
            })
            
            # 调用LLM（非流式）
            response = await llm_service.chat_sync(messages=context)
            
            # 提取AI回复
            ai_content = ""
            if "choices" in response and len(response["choices"]) > 0:
                ai_content = response["choices"][0]["message"]["content"]
            
            # 创建AI消息
            ai_message = Message(
                conversation_id=conversation_id,
                role="assistant",
                content=ai_content,
                message_type="text",
                meta_data={
                    "provider": message_data.provider,
                    "model": message_data.model,
                    "usage": response.get("usage", {})
                }
            )
            db.add(ai_message)
            db.commit()
            db.refresh(ai_message)
            
            # 返回用户消息和AI回复
            return {
                "user_message": {
                    "id": user_message.id,
                    "role": user_message.role,
                    "content": user_message.content,
                    "message_type": user_message.message_type,
                    "created_at": user_message.created_at.isoformat()
                },
                "assistant_message": {
                    "id": ai_message.id,
                    "role": ai_message.role,
                    "content": ai_message.content,
                    "message_type": ai_message.message_type,
                    "created_at": ai_message.created_at.isoformat(),
                    "meta_data": ai_message.meta_data
                }
            }
            
        except Exception as e:
            logger.error(f"LLM调用失败: {e}")
            raise HTTPException(status_code=500, detail=f"AI回复生成失败: {str(e)}")
    finally:
        db.close()


@router.get("/{conversation_id}/messages")
async def get_messages(
    conversation_id: int,
    credentials=Depends(verify_token)
):
    """获取消息历史"""
    
    db = SessionLocal()
    try:
        # 检查会话是否存在
        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id
        ).first()
        
        if not conversation:
            raise HTTPException(status_code=404, detail="会话不存在")
        
        # 验证会话所有权
        user_id = credentials.get("sub")
        if conversation.user_id != user_id:
            raise HTTPException(status_code=403, detail="无权访问此会话")
        
        # 获取消息历史
        messages = db.query(Message).filter(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at).all()
        
        return [
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content,
                "message_type": msg.message_type,
                "created_at": msg.created_at.isoformat(),
                "meta_data": msg.meta_data
            }
            for msg in messages
        ]
    finally:
        db.close()


@router.post("/{conversation_id}/messages/stream")
async def send_message_stream(
    conversation_id: int,
    message_data: MessageCreate,
    credentials=Depends(verify_token)
):
    """发送消息并流式获取AI回复"""
    
    # 验证API Key
    if not message_data.api_key:
        raise HTTPException(status_code=400, detail="请提供API Key")
    
    async def generate_response():
        try:
            db = SessionLocal()
            try:
                # 检查会话是否存在
                conversation = db.query(Conversation).filter(
                    Conversation.id == conversation_id
                ).first()
                
                if not conversation:
                    yield f"data: {json.dumps({'error': '会话不存在'})}\n\n"
                    return
                
                # 获取用户ID
                user_id = credentials.get("sub")
                
                # 验证会话所有权
                if conversation.user_id != user_id:
                    yield f"data: {json.dumps({'error': '无权访问此会话'})}\n\n"
                    return
                
                # 创建用户消息
                user_message = Message(
                    conversation_id=conversation_id,
                    role="user",
                    content=message_data.content,
                    message_type=message_data.message_type
                )
                db.add(user_message)
                db.commit()
                
                # 发送用户消息ID
                yield f"data: {json.dumps({'type': 'user_message', 'id': user_message.id, 'content': message_data.content})}\n\n"
                
                # 获取LLM服务
                llm_service = get_llm_service(
                    provider=message_data.provider,
                    api_key=message_data.api_key,
                    model=message_data.model
                )
                
                # 获取对话上下文
                context = await get_conversation_context(conversation_id)
                context.append({
                    "role": "user",
                    "content": message_data.content
                })
                
                # 流式调用LLM
                ai_content = ""
                async for chunk in llm_service.chat(messages=context):
                    ai_content += chunk
                    yield f"data: {json.dumps({'type': 'content', 'content': chunk})}\n\n"
                
                # 创建AI消息
                ai_message = Message(
                    conversation_id=conversation_id,
                    role="assistant",
                    content=ai_content,
                    message_type="text",
                    meta_data={
                        "provider": message_data.provider,
                        "model": message_data.model
                    }
                )
                db.add(ai_message)
                db.commit()
                
                # 发送完成消息
                yield f"data: {json.dumps({'type': 'done', 'id': ai_message.id})}\n\n"
                
            except Exception as e:
                logger.error(f"流式回复生成失败: {e}")
                yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"
            finally:
                db.close()
                
        except Exception as e:
            logger.error(f"流式回复生成失败: {e}")
            yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"
    
    return StreamingResponse(
        generate_response(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )