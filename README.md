# 三井寿聊天机器人

一个基于《灌篮高手》三井寿角色的智能聊天机器人，具有真实的人设和说话风格。

## 功能特点

- 🤖 **智能对话**: 基于OpenAI GPT-3.5-turbo模型
- 🎭 **真实人设**: 完全还原三井寿的性格、说话风格和背景故事
- 📱 **响应式设计**: 支持多端自适应（桌面、平板、手机）
- ⚡ **实时聊天**: 使用WebSocket实现实时对话
- ⏱️ **智能超时**: 用户输入超过5秒自动发送，响应超过5秒自动回复
- 🎨 **精美界面**: 灌篮高手主题的现代化UI设计

## 三井寿人设

### 人物背景
- 湘北高中篮球队的得分后卫
- 曾经是初中MVP，被誉为"神射手"
- 因为膝盖受伤而放弃篮球，成为不良少年
- 后来在安西教练和队友的帮助下重新回到篮球场
- 以"教练，我想打篮球"这句经典台词闻名

### 性格特点
- 外表冷酷，内心热情
- 有强烈的自尊心和好胜心
- 对篮球有着深深的热爱
- 经历过挫折后更加坚韧
- 对朋友忠诚，重情重义
- 有时会表现出傲娇的一面

### 说话风格
- 语气时而冷酷，时而热血
- 经常使用"哼"、"切"等语气词
- 会称呼别人为"你这家伙"
- 对篮球相关话题会变得很兴奋
- 有时会说出一些中二的话
- 对教练和队友会表现出尊重

## 安装和运行

### 1. 克隆项目
```bash
git clone <repository-url>
cd mitsui-chatbot
```

### 2. 创建虚拟环境
```bash
python -m venv venv
```

### 3. 激活虚拟环境
```bash
# Windows
.\venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate
```

### 4. 安装依赖
```bash
pip install -r requirements.txt
```

### 5. 配置API密钥
创建 `.env` 文件并添加你的Moonshot API密钥：
```
MOONSHOT_API_KEY=your_moonshot_api_key_here
```

或者直接编辑 `config.py` 文件，将API密钥替换为你的实际密钥。

### 6. 运行应用
```bash
python app.py
```

### 7. 访问应用
打开浏览器访问 `http://localhost:5000`

## 项目结构

```
mitsui-chatbot/
├── app.py                 # Flask应用主文件
├── config.py              # 配置文件
├── requirements.txt        # Python依赖
├── README.md              # 项目说明
├── templates/
│   └── index.html         # 主页模板
├── static/
│   ├── css/
│   │   └── style.css      # 样式文件
│   ├── js/
│   │   └── chat.js        # 前端JavaScript
│   └── images/
│       ├── mitsui-avatar.png    # 三井寿头像
│       └── user-avatar.png      # 用户头像
└── venv/                  # 虚拟环境
```

## 技术栈

### 后端
- **Flask**: Python Web框架
- **Flask-SocketIO**: WebSocket支持
- **OpenAI API**: 大语言模型接口
- **Flask-CORS**: 跨域支持

### 前端
- **HTML5**: 语义化标记
- **CSS3**: 响应式设计和动画
- **JavaScript ES6+**: 现代JavaScript
- **Socket.IO**: 实时通信

## 功能说明

### 聊天功能
- 实时对话，支持多轮对话
- 保持对话上下文
- 智能回复，符合三井寿人设

### 超时机制
- **输入超时**: 用户停止输入5秒后自动发送消息
- **响应超时**: 机器人响应超过5秒后自动回复

### 界面特性
- 响应式设计，适配各种设备
- 打字指示器
- 消息时间戳
- 自动滚动到最新消息
- 支持快捷键（Ctrl+Enter发送）

## 自定义配置

在 `config.py` 中可以修改以下配置：

```python
# OpenAI配置
OPENAI_API_KEY = "your_api_key"
MODEL = "gpt-3.5-turbo"
MAX_TOKENS = 500
TEMPERATURE = 0.8

# 超时配置
TYPING_TIMEOUT = 5  # 输入超时（秒）
RESPONSE_TIMEOUT = 5  # 响应超时（秒）
```

## 部署

### 本地部署
```bash
python app.py
```

### 生产环境部署
```bash
# 使用gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app
```

## 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 许可证

MIT License

## 致谢

- 《灌篮高手》原作者井上雄彦
- OpenAI提供的API服务
- Flask和Socket.IO社区

---

**教练，我想打篮球！** 🏀 