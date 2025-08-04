// 聊天机器人JavaScript功能
class MitsuiChatbot {
    constructor() {
        this.socket = null;
        this.typingTimer = null;
        this.responseTimer = null;
        this.isTyping = false;
        this.sessionId = this.generateSessionId();
        
        this.initializeElements();
        this.initializeSocket();
        this.bindEvents();
        this.setWelcomeTime();
    }

    initializeElements() {
        this.messageInput = document.getElementById('messageInput');
        this.sendButton = document.getElementById('sendButton');
        this.chatMessages = document.getElementById('chatMessages');
        this.typingIndicator = document.getElementById('typingIndicator');
    }

    initializeSocket() {
        // 连接WebSocket
        this.socket = io();
        
        this.socket.on('connect', () => {
            console.log('已连接到服务器');
        });

        this.socket.on('receive_message', (data) => {
            this.hideTypingIndicator();
            this.addBotMessage(data.message);
        });

        this.socket.on('disconnect', () => {
            console.log('与服务器断开连接');
        });
    }

    bindEvents() {
        // 发送按钮点击事件
        this.sendButton.addEventListener('click', () => {
            this.sendMessage();
        });

        // 输入框回车事件
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // 输入框输入事件 - 实现5秒超时机制
        this.messageInput.addEventListener('input', () => {
            this.handleInputChange();
        });

        // 自动调整输入框高度
        this.messageInput.addEventListener('input', () => {
            this.adjustTextareaHeight();
        });
    }

    handleInputChange() {
        // 清除之前的定时器
        if (this.typingTimer) {
            clearTimeout(this.typingTimer);
        }

        // 如果用户停止输入超过5秒，自动发送消息
        this.typingTimer = setTimeout(() => {
            const message = this.messageInput.value.trim();
            if (message) {
                this.sendMessage();
            }
        }, 5000); // 5秒超时
    }

    sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;

        // 清除输入超时定时器
        if (this.typingTimer) {
            clearTimeout(this.typingTimer);
            this.typingTimer = null;
        }

        // 添加用户消息
        this.addUserMessage(message);

        // 清空输入框
        this.messageInput.value = '';
        this.adjustTextareaHeight();

        // 显示打字指示器
        this.showTypingIndicator();

        // 发送消息到服务器
        this.socket.emit('send_message', {
            message: message,
            session_id: this.sessionId
        });

        // 设置响应超时（5秒后强制回复）
        this.responseTimer = setTimeout(() => {
            if (this.isTyping) {
                this.hideTypingIndicator();
                this.addBotMessage("哼，你这家伙问的问题有点复杂。不过没关系，我们继续聊吧！");
            }
        }, 5000);
    }

    addUserMessage(message) {
        const messageElement = this.createMessageElement(message, 'user');
        this.chatMessages.appendChild(messageElement);
        this.scrollToBottom();
    }

    addBotMessage(message) {
        // 清除响应超时定时器
        if (this.responseTimer) {
            clearTimeout(this.responseTimer);
            this.responseTimer = null;
        }

        const messageElement = this.createMessageElement(message, 'bot');
        this.chatMessages.appendChild(messageElement);
        this.scrollToBottom();
    }

    createMessageElement(message, type) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        
        const img = document.createElement('img');
        if (type === 'bot') {
            img.src = '/static/images/mitsui-avatar.jpg';
            img.alt = '三井寿';
        } else {
            img.src = '/static/images/user-avatar.png';
            img.alt = '用户';
        }
        avatar.appendChild(img);

        const content = document.createElement('div');
        content.className = 'message-content';

        const text = document.createElement('div');
        text.className = 'message-text';
        text.textContent = message;

        const time = document.createElement('div');
        time.className = 'message-time';
        time.textContent = this.getCurrentTime();

        content.appendChild(text);
        content.appendChild(time);

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);

        return messageDiv;
    }

    showTypingIndicator() {
        this.isTyping = true;
        this.typingIndicator.style.display = 'flex';
        this.scrollToBottom();
    }

    hideTypingIndicator() {
        this.isTyping = false;
        this.typingIndicator.style.display = 'none';
    }

    adjustTextareaHeight() {
        this.messageInput.style.height = 'auto';
        this.messageInput.style.height = Math.min(this.messageInput.scrollHeight, 120) + 'px';
    }

    scrollToBottom() {
        setTimeout(() => {
            this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
        }, 100);
    }

    getCurrentTime() {
        const now = new Date();
        const hours = now.getHours().toString().padStart(2, '0');
        const minutes = now.getMinutes().toString().padStart(2, '0');
        return `${hours}:${minutes}`;
    }

    setWelcomeTime() {
        const welcomeTime = document.getElementById('welcomeTime');
        if (welcomeTime) {
            welcomeTime.textContent = this.getCurrentTime();
        }
    }

    generateSessionId() {
        return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
    }
}

// 页面加载完成后初始化聊天机器人
document.addEventListener('DOMContentLoaded', () => {
    new MitsuiChatbot();
});

// 添加一些键盘快捷键
document.addEventListener('keydown', (e) => {
    // Ctrl+Enter 发送消息
    if (e.ctrlKey && e.key === 'Enter') {
        e.preventDefault();
        const sendButton = document.getElementById('sendButton');
        if (sendButton && !sendButton.disabled) {
            sendButton.click();
        }
    }
}); 