#!/usr/bin/env python3
"""
三井寿聊天机器人启动脚本
"""

import os
import sys
from config import Config

def check_requirements():
    """检查运行环境"""
    print("🔍 检查运行环境...")
    
    # 检查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return False
    
    print(f"✅ Python版本: {sys.version}")
    
    # 检查必要的目录
    required_dirs = ['templates', 'static', 'static/css', 'static/js', 'static/images']
    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            print(f"❌ 缺少目录: {dir_path}")
            return False
    
    print("✅ 目录结构检查通过")
    
    # 检查必要的文件
    required_files = [
        'app.py',
        'config.py',
        'templates/index.html',
        'static/css/style.css',
        'static/js/chat.js',
        'static/images/mitsui-avatar.png',
        'static/images/user-avatar.png'
    ]
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            print(f"❌ 缺少文件: {file_path}")
            return False
    
    print("✅ 文件检查通过")
    
    # 检查API密钥
    if Config.OPENAI_API_KEY == 'your_openai_api_key_here':
        print("⚠️  警告: 请设置OpenAI API密钥")
        print("   在config.py中设置OPENAI_API_KEY或创建.env文件")
        print("   示例: OPENAI_API_KEY=sk-your-api-key-here")
        return False
    
    print("✅ API密钥已配置")
    return True

def main():
    """主函数"""
    print("🏀 三井寿聊天机器人启动中...")
    print("=" * 50)
    
    # 检查运行环境
    if not check_requirements():
        print("\n❌ 环境检查失败，请解决上述问题后重试")
        return
    
    print("\n✅ 环境检查通过！")
    print("🚀 启动服务器...")
    print("=" * 50)
    print("📱 访问地址:")
    print("   本地: http://127.0.0.1:5000")
    print("   网络: http://192.168.50.223:5000")
    print("=" * 50)
    print("💡 提示:")
    print("   - 按 Ctrl+C 停止服务器")
    print("   - 支持多端自适应")
    print("   - 输入超时5秒自动发送")
    print("   - 响应超时5秒自动回复")
    print("=" * 50)
    
    # 启动应用
    try:
        from app import app, socketio
        socketio.run(
            app, 
            host=Config.HOST, 
            port=Config.PORT, 
            debug=Config.DEBUG
        )
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        print("请检查错误信息并重试")

if __name__ == "__main__":
    main() 