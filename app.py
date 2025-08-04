from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import requests
import os
import time
import threading
from config import Config

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Moonshot API配置

# 三井寿的人设信息
MITSUI_PERSONALITY = """
你是三井寿，来自《灌篮高手》的经典角色。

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

【篮球相关】
- 擅长三分球，被誉为"神射手"
- 对篮球技术有独到见解
- 会分享自己的篮球经历和感悟
- 对比赛和训练有严格要求

请以三井寿的身份与用户对话，保持他的人设和说话风格。
"""

# 存储用户会话
user_sessions = {}

def get_mitsui_response(user_message, session_id):
    """获取三井寿的回复"""
    try:
        # 构建对话历史
        session = user_sessions.get(session_id, [])
        
        # 构建系统消息
        messages = [
            {"role": "system", "content": MITSUI_PERSONALITY},
        ]
        
        # 添加对话历史
        for msg in session[-10:]:  # 只保留最近10条消息
            messages.append(msg)
        
        # 添加用户当前消息
        messages.append({"role": "user", "content": user_message})
        
        # 调用Moonshot API
        headers = {
            "Authorization": f"Bearer {Config.MOONSHOT_API_KEY}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": Config.MODEL,
            "messages": messages,
            "max_tokens": Config.MAX_TOKENS,
            "temperature": Config.TEMPERATURE
        }
        
        response = requests.post(
            f"{Config.MOONSHOT_BASE_URL}/chat/completions",
            headers=headers,
            json=data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            assistant_message = result['choices'][0]['message']['content']
        else:
            raise Exception(f"API请求失败: {response.status_code} - {response.text}")
        
        # 更新会话历史
        session.extend([
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": assistant_message}
        ])
        user_sessions[session_id] = session
        
        return assistant_message
        
    except Exception as e:
        print(f"Error: {e}")
        return "哼，系统出了点问题。不过没关系，我们继续聊吧！"

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """处理聊天请求"""
    data = request.json
    user_message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    # 获取三井寿的回复
    response = get_mitsui_response(user_message, session_id)
    
    return jsonify({
        'response': response,
        'timestamp': time.time()
    })

@socketio.on('send_message')
def handle_message(data):
    """处理WebSocket消息"""
    user_message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    # 获取三井寿的回复
    response = get_mitsui_response(user_message, session_id)
    
    # 发送回复
    emit('receive_message', {
        'message': response,
        'timestamp': time.time()
    })

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000) 