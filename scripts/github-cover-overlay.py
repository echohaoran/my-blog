#!/usr/bin/env python3
"""Overlay verified text on GitHub cover images using PIL."""
import os
import hashlib
from PIL import Image, ImageDraw, ImageFont

INPUT_DIR = '/tmp'
OUTPUT_DIR = '/home/echowang/my-blog/assets/github-ai-20260829'

def find_cjk_font():
    """Find a CJK-capable font."""
    font_paths = [
        '/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc',
        '/usr/share/fonts/truetype/noto/NotoSansCJKsc-Regular.ttc',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            return fp
    return None

def overlay_cover(input_path, output_path, date, label, projects):
    """Overlay text on cover image."""
    img = Image.open(input_path).convert('RGB')
    width, height = img.size
    
    draw = ImageDraw.Draw(img)
    
    # Find font
    font_path = find_cjk_font()
    if font_path:
        title_font = ImageFont.truetype(font_path, int(width * 0.05))
        body_font = ImageFont.truetype(font_path, int(width * 0.025))
    else:
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()
    
    # Draw date at top right
    date_text = date
    bbox = draw.textbbox((0, 0), date_text, font=title_font)
    text_width = bbox[2] - bbox[0]
    draw.text((width - text_width - 40, 50), date_text, fill='white', font=title_font)
    
    # Draw Chinese label below date
    label_text = label
    bbox = draw.textbbox((0, 0), label_text, font=title_font)
    text_width = bbox[2] - bbox[0]
    draw.text((width - text_width - 40, 120), label_text, fill='white', font=title_font)
    
    # Draw project names centered at bottom
    for i, project in enumerate(projects):
        y_pos = height - 200 - (i * 70)
        bbox = draw.textbbox((0, 0), project, font=body_font)
        text_width = bbox[2] - bbox[0]
        draw.text(((width - text_width) // 2, y_pos), project, fill='white', font=body_font)
    
    img.save(output_path, 'PNG')
    return output_path

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Cover 1: Today Hot (using MiniMax generated background)
    input1 = f'{INPUT_DIR}/github-today-hot-cover.png'
    output1 = f'{OUTPUT_DIR}/github-today-hot.png'
    if os.path.exists(input1):
        overlay_cover(input1, output1, '2026-08-29', '今日热榜', [
            'bytedance/deer-flow',
            'google-gemini/gemini-cli',
            'langchain-ai/langgraph'
        ])
        print(f"Generated: {output1}")
    
    # Cover 2: Rising (using MiniMax generated background)
    input2 = f'{INPUT_DIR}/github-rising-cover.png'
    output2 = f'{OUTPUT_DIR}/github-rising.png'
    if os.path.exists(input2):
        overlay_cover(input2, output2, '2026-08-29', '热度趋势榜', [
            'openai/openai-agents-python',
            'AstrBotDevs/AstrBot',
            'khoj-ai/khoj'
        ])
        print(f"Generated: {output2}")
    
    # Verify
    for f in ['github-today-hot.png', 'github-rising.png']:
        path = f'{OUTPUT_DIR}/{f}'
        if os.path.exists(path):
            size = os.path.getsize(path)
            img = Image.open(path)
            h = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
            print(f"{f}: {img.size}, {size} bytes, SHA256: {h}")

if __name__ == '__main__':
    main()
