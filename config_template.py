import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """应用配置类"""
    
    # Moonshot API配置
    MOONSHOT_API_KEY = os.getenv('MOONSHOT_API_KEY', 'your_moonshot_api_key_here')
    MOONSHOT_BASE_URL = "https://api.moonshot.cn/v1"
    
    # Flask配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'mitsui-chatbot-secret-key')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # 服务器配置
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # 聊天机器人配置
    MAX_TOKENS = 500
    TEMPERATURE = 0.8
    MODEL = "moonshot-v1-8k"
    
    # 超时配置（秒）
    TYPING_TIMEOUT = 5
    RESPONSE_TIMEOUT = 5 