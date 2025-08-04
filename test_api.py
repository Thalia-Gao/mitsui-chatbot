#!/usr/bin/env python3
"""
OpenAI API连接测试脚本
"""

import openai
from config import Config

def test_openai_connection():
    """测试OpenAI API连接"""
    print("🔍 测试OpenAI API连接...")
    print("=" * 50)
    
    # 检查API密钥
    api_key = Config.OPENAI_API_KEY
    print(f"API密钥: {api_key[:10]}..." if len(api_key) > 10 else f"API密钥: {api_key}")
    
    if api_key == 'your_openai_api_key_here':
        print("❌ 错误: 请设置有效的OpenAI API密钥")
        print("💡 解决方法:")
        print("   1. 在config.py中直接设置:")
        print("      OPENAI_API_KEY = 'sk-your-actual-api-key'")
        print("   2. 或创建.env文件:")
        print("      OPENAI_API_KEY=sk-your-actual-api-key")
        return False
    
    try:
        # 创建客户端
        client = openai.OpenAI(api_key=api_key)
        
        # 发送测试请求
        print("📡 发送测试请求...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "你好，请回复'测试成功'"}
            ],
            max_tokens=50,
            temperature=0.7
        )
        
        reply = response.choices[0].message.content
        print(f"✅ API连接成功!")
        print(f"📝 回复: {reply}")
        return True
        
    except openai.AuthenticationError:
        print("❌ 认证失败: API密钥无效")
        print("💡 请检查API密钥是否正确")
        return False
        
    except openai.RateLimitError:
        print("❌ 请求频率限制: API调用次数超限")
        print("💡 请检查API账户余额和调用限制")
        return False
        
    except openai.APIError as e:
        print(f"❌ API错误: {e}")
        return False
        
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        return False

def main():
    """主函数"""
    print("🏀 OpenAI API连接测试")
    print("=" * 50)
    
    success = test_openai_connection()
    
    if success:
        print("\n🎉 API连接测试成功!")
        print("✅ 三井寿聊天机器人可以正常使用")
    else:
        print("\n❌ API连接测试失败!")
        print("🔧 请解决上述问题后重试")

if __name__ == "__main__":
    main() 