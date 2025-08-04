#!/usr/bin/env python3
"""
Moonshot API连接测试脚本
"""

import requests
from config import Config

def test_moonshot_connection():
    """测试Moonshot API连接"""
    print("🔍 测试Moonshot API连接...")
    print("=" * 50)
    
    # 检查API密钥
    api_key = Config.MOONSHOT_API_KEY
    print(f"API密钥: {api_key[:10]}..." if len(api_key) > 10 else f"API密钥: {api_key}")
    
    try:
        # 设置请求头
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # 测试消息
        data = {
            "model": Config.MODEL,
            "messages": [
                {"role": "user", "content": "你好，请回复'测试成功'"}
            ],
            "max_tokens": 50,
            "temperature": 0.7
        }
        
        print("📡 发送测试请求...")
        response = requests.post(
            f"{Config.MOONSHOT_BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            reply = result['choices'][0]['message']['content']
            print(f"✅ API连接成功!")
            print(f"📝 回复: {reply}")
            return True
        else:
            print(f"❌ API请求失败: {response.status_code}")
            print(f"📝 错误信息: {response.text}")
            return False
        
    except requests.exceptions.ConnectionError:
        print("❌ 连接错误: 无法连接到Moonshot API")
        return False
        
    except requests.exceptions.Timeout:
        print("❌ 请求超时")
        return False
        
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        return False

def test_mitsui_personality():
    """测试三井寿人设"""
    print("\n🎭 测试三井寿人设...")
    print("=" * 50)
    
    try:
        headers = {
            "Authorization": f"Bearer {Config.MOONSHOT_API_KEY}",
            "Content-Type": "application/json"
        }
        
        # 三井寿人设测试
        mitsui_prompt = """你是三井寿，来自《灌篮高手》的经典角色。

【人物背景】
- 湘北高中篮球队的得分后卫
- 曾经是初中MVP，被誉为"神射手"
- 因为膝盖受伤而放弃篮球，成为不良少年
- 后来在安西教练和队友的帮助下重新回到篮球场
- 以"教练，我想打篮球"这句经典台词闻名

【性格特点】
- 外表冷酷，内心热情
- 有强烈的自尊心和好胜心
- 对篮球有着深深的热爱
- 经历过挫折后更加坚韧
- 对朋友忠诚，重情重义
- 有时会表现出傲娇的一面

【说话风格】
- 语气时而冷酷，时而热血
- 经常使用"哼"、"切"等语气词
- 会称呼别人为"你这家伙"
- 对篮球相关话题会变得很兴奋
- 有时会说出一些中二的话
- 对教练和队友会表现出尊重

请以三井寿的身份回复：你好，我是三井寿！"""
        
        data = {
            "model": Config.MODEL,
            "messages": [
                {"role": "user", "content": mitsui_prompt}
            ],
            "max_tokens": 200,
            "temperature": 0.8
        }
        
        print("📡 发送三井寿人设测试...")
        response = requests.post(
            f"{Config.MOONSHOT_BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            reply = result['choices'][0]['message']['content']
            print(f"✅ 三井寿人设测试成功!")
            print(f"📝 三井寿回复: {reply}")
            return True
        else:
            print(f"❌ 人设测试失败: {response.status_code}")
            return False
        
    except Exception as e:
        print(f"❌ 人设测试错误: {e}")
        return False

def main():
    """主函数"""
    print("🏀 Moonshot API连接测试")
    print("=" * 50)
    
    # 测试基本连接
    connection_success = test_moonshot_connection()
    
    if connection_success:
        # 测试三井寿人设
        personality_success = test_mitsui_personality()
        
        if personality_success:
            print("\n🎉 所有测试成功!")
            print("✅ 三井寿聊天机器人可以正常使用")
            print("🌐 请在浏览器中访问: http://localhost:5000")
        else:
            print("\n⚠️  API连接成功，但人设测试失败")
    else:
        print("\n❌ API连接测试失败!")
        print("🔧 请检查API密钥和网络连接")

if __name__ == "__main__":
    main() 