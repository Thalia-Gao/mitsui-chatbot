#!/usr/bin/env python3
"""
创建默认头像图片的脚本
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_avatar(text, filename, size=(200, 200), bg_color=(255, 107, 53), text_color=(255, 255, 255)):
    """创建简单的头像图片"""
    
    # 创建图片
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    
    # 尝试加载字体，如果失败则使用默认字体
    try:
        # 尝试使用系统字体
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 60)
        except:
            font = ImageFont.load_default()
    
    # 计算文本位置
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    # 绘制文本
    draw.text((x, y), text, fill=text_color, font=font)
    
    # 保存图片
    img.save(filename)
    print(f"已创建头像: {filename}")

def main():
    """主函数"""
    
    # 确保images目录存在
    images_dir = "static/images"
    os.makedirs(images_dir, exist_ok=True)
    
    # 创建三井寿头像
    create_avatar(
        "三", 
        os.path.join(images_dir, "mitsui-avatar.png"),
        bg_color=(255, 107, 53),  # 橙色
        text_color=(255, 255, 255)
    )
    
    # 创建用户头像
    create_avatar(
        "用", 
        os.path.join(images_dir, "user-avatar.png"),
        bg_color=(102, 126, 234),  # 蓝色
        text_color=(255, 255, 255)
    )
    
    print("头像创建完成！")

if __name__ == "__main__":
    main() 