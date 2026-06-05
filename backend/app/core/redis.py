"""
Redis连接管理
"""
import redis
from redis import Redis
from typing import Optional

from app.core.config import settings

# 创建Redis连接池
redis_pool = redis.ConnectionPool.from_url(
    settings.REDIS_URL,
    decode_responses=True,
    max_connections=10,
)

# 创建Redis客户端
redis_client: Optional[Redis] = None


def get_redis() -> Redis:
    """
    获取Redis客户端
    用于FastAPI的依赖注入
    """
    global redis_client
    if redis_client is None:
        redis_client = Redis(connection_pool=redis_pool)
    return redis_client


async def close_redis():
    """关闭Redis连接"""
    global redis_client
    if redis_client:
        await redis_client.close()
        redis_client = None