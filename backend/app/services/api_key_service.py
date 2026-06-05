"""
API Key管理服务
"""
import json
from typing import Optional, Dict
import logging

logger = logging.getLogger(__name__)


class APIKeyService:
    """API Key管理服务"""
    
    def __init__(self):
        self.api_keys_file = "api_keys.json"
    
    def save_api_key(self, user_id: int, provider: str, api_key: str, model: str = "glm-4") -> bool:
        """保存用户的API Key"""
        try:
            # 读取现有API Keys
            api_keys = self._load_api_keys()
            
            # 更新或添加API Key
            user_key = str(user_id)
            if user_key not in api_keys:
                api_keys[user_key] = {}
            
            api_keys[user_key][provider] = {
                "api_key": api_key,
                "model": model
            }
            
            # 保存到文件
            self._save_api_keys(api_keys)
            logger.info(f"成功保存用户 {user_id} 的 {provider} API Key")
            return True
            
        except Exception as e:
            logger.error(f"保存API Key失败: {e}")
            return False
    
    def get_api_key(self, user_id: int, provider: str) -> Optional[Dict[str, str]]:
        """获取用户的API Key"""
        try:
            api_keys = self._load_api_keys()
            user_key = str(user_id)
            
            if user_key in api_keys and provider in api_keys[user_key]:
                return api_keys[user_key][provider]
            
            return None
            
        except Exception as e:
            logger.error(f"获取API Key失败: {e}")
            return None
    
    def _load_api_keys(self) -> Dict:
        """加载API Keys"""
        try:
            with open(self.api_keys_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
        except Exception as e:
            logger.error(f"加载API Keys失败: {e}")
            return {}
    
    def _save_api_keys(self, api_keys: Dict) -> bool:
        """保存API Keys"""
        try:
            with open(self.api_keys_file, 'w') as f:
                json.dump(api_keys, f, indent=2)
            return True
        except Exception as e:
            logger.error(f"保存API Keys失败: {e}")
            return False


# 全局实例
api_key_service = APIKeyService()