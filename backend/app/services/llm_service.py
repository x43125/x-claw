"""
大模型服务 - 支持多个LLM提供商
"""
import httpx
import json
from typing import AsyncGenerator, Dict, List, Optional, Any
from datetime import datetime
import logging

from app.core.config import settings
from app.models.conversation import Conversation
from app.models.message import Message

logger = logging.getLogger(__name__)


class LLMService:
    """大模型服务基类"""
    
    def __init__(self, api_key: str, model: str = None):
        self.api_key = api_key
        self.model = model or settings.DEFAULT_LLM_MODEL
    
    async def chat(
        self, 
        messages: List[Dict[str, str]], 
        stream: bool = False,
        **kwargs
    ) -> AsyncGenerator[str, None]:
        """聊天接口"""
        raise NotImplementedError
    
    async def chat_sync(
        self, 
        messages: List[Dict[str, str]], 
        **kwargs
    ) -> Dict[str, Any]:
        """同步聊天接口"""
        raise NotImplementedError


class ZhipuLLMService(LLMService):
    """智谱AI服务"""
    
    def __init__(self, api_key: str, model: str = "glm-4"):
        super().__init__(api_key, model)
        self.base_url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        self.api_key = api_key
    
    async def chat(
        self, 
        messages: List[Dict[str, str]], 
        stream: bool = False,
        **kwargs
    ) -> AsyncGenerator[str, None]:
        """智谱AI聊天接口 - 流式"""
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": True,
            **kwargs
        }
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                async with client.stream("POST", self.base_url, headers=headers, json=payload) as response:
                    response.raise_for_status()
                    async for line in response.aiter_lines():
                        if line.startswith("data: "):
                            data = line[6:]  # Remove "data: " prefix
                            if data == "[DONE]":
                                break
                            try:
                                chunk = json.loads(data)
                                if "choices" in chunk and len(chunk["choices"]) > 0:
                                    delta = chunk["choices"][0].get("delta", {})
                                    content = delta.get("content", "")
                                    if content:
                                        yield content
                            except json.JSONDecodeError:
                                continue
                    
        except httpx.HTTPError as e:
            logger.error(f"智谱AI API调用失败: {e}")
            raise Exception(f"LLM API调用失败: {str(e)}")
    
    async def chat_sync(
        self, 
        messages: List[Dict[str, str]], 
        **kwargs
    ) -> Dict[str, Any]:
        """智谱AI聊天接口 - 非流式"""
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            **kwargs
        }
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(self.base_url, headers=headers, json=payload)
                response.raise_for_status()
                return response.json()
                    
        except httpx.HTTPError as e:
            logger.error(f"智谱AI API调用失败: {e}")
            raise Exception(f"LLM API调用失败: {str(e)}")


class OpenAILLMService(LLMService):
    """OpenAI服务"""
    
    def __init__(self, api_key: str, model: str = "gpt-4"):
        super().__init__(api_key, model)
        self.base_url = "https://api.openai.com/v1/chat/completions"
    
    async def chat(
        self, 
        messages: List[Dict[str, str]], 
        stream: bool = False,
        **kwargs
    ) -> AsyncGenerator[str, None]:
        """OpenAI聊天接口 - 流式"""
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": True,
            **kwargs
        }
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                async with client.stream("POST", self.base_url, headers=headers, json=payload) as response:
                    response.raise_for_status()
                    async for line in response.aiter_lines():
                        if line.startswith("data: "):
                            data = line[6:]
                            if data == "[DONE]":
                                break
                            try:
                                chunk = json.loads(data)
                                if "choices" in chunk and len(chunk["choices"]) > 0:
                                    delta = chunk["choices"][0].get("delta", {})
                                    content = delta.get("content", "")
                                    if content:
                                        yield content
                            except json.JSONDecodeError:
                                continue
                    
        except httpx.HTTPError as e:
            logger.error(f"OpenAI API调用失败: {e}")
            raise Exception(f"LLM API调用失败: {str(e)}")
    
    async def chat_sync(
        self, 
        messages: List[Dict[str, str]], 
        **kwargs
    ) -> Dict[str, Any]:
        """OpenAI聊天接口 - 非流式"""
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            **kwargs
        }
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(self.base_url, headers=headers, json=payload)
                response.raise_for_status()
                return response.json()
                    
        except httpx.HTTPError as e:
            logger.error(f"OpenAI API调用失败: {e}")
            raise Exception(f"LLM API调用失败: {str(e)}")


def get_llm_service(provider: str, api_key: str, model: str = None) -> LLMService:
    """获取LLM服务实例"""
    
    if provider == "zhipu":
        return ZhipuLLMService(api_key, model or "glm-4")
    elif provider == "openai":
        return OpenAILLMService(api_key, model or "gpt-4")
    else:
        raise ValueError(f"不支持的LLM提供商: {provider}")


async def get_conversation_context(
    conversation_id: int,
    max_rounds: int = 10
) -> List[Dict[str, str]]:
    """获取对话上下文"""
    from app.core.database import SessionLocal
    
    db = SessionLocal()
    try:
        # 获取对话历史，按照时间顺序
        messages = db.query(Message).filter(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at).limit(max_rounds * 2).all()
        
        # 转换为消息格式
        context = []
        for msg in messages:
            context.append({
                "role": msg.role,
                "content": msg.content
            })
        
        return context
    finally:
        db.close()