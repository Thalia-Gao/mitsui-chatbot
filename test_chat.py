#!/usr/bin/env python3
"""
三井寿聊天机器人测试脚本
"""

import requests
import json
import time

def test_chat_api():
    """测试聊天API"""
    print("🧪 测试三井寿聊天机器人API...")
    print("=" * 50)
    
    # 测试消息
    test_messages = [
        "你好，三井寿！",
        "你最喜欢什么？",
        "能告诉我你的篮球经历吗？",
        "教练，我想打篮球！"
    ]
    
    base_url = "http://localhost:5000"
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n📝 测试消息 {i}: {message}")
        
        try:
            # 发送POST请求
            response = requests.post(
                f"{base_url}/chat",
                json={
                    "message": message,
                    "session_id": "test_session"
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 回复: {data['response']}")
            else:
                print(f"❌ 请求失败: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ 无法连接到服务器，请确保服务器正在运行")
            return False
        except requests.exceptions.Timeout:
            print("❌ 请求超时")
        except Exception as e:
            print(f"❌ 错误: {e}")
        
        time.sleep(1)  # 避免请求过快
    
    print("\n✅ API测试完成！")
    return True

def test_web_interface():
    """测试Web界面"""
    print("\n🌐 测试Web界面...")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:5000", timeout=5)
        
        if response.status_code == 200:
            print("✅ Web界面访问正常")
            print("📱 请在浏览器中访问: http://localhost:5000")
            return True
        else:
            print(f"❌ Web界面访问失败: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到Web界面，请确保服务器正在运行")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def main():
    """主函数"""
    print("🏀 三井寿聊天机器人功能测试")
    print("=" * 50)
    
    # 等待服务器启动
    print("⏳ 等待服务器启动...")
    time.sleep(2)
    
    # 测试Web界面
    if not test_web_interface():
        return
    
    # 测试聊天API
    test_chat_api()
    
    print("\n🎉 测试完成！")
    print("💡 提示:")
    print("   - 在浏览器中访问 http://localhost:5000 开始聊天")
    print("   - 支持实时对话和5秒超时机制")
    print("   - 界面完全响应式，支持手机和电脑")

if __name__ == "__main__":
    main() 