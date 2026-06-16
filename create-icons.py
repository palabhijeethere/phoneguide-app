from PIL import Image, ImageDraw, ImageFont
import os

for size in [192, 512]:
    img = Image.new('RGB', (size, size), '#4F7EF7')
    draw = ImageDraw.Draw(img)
    emoji_size = int(size * 0.55)
    # Draw a rounded rect background
    draw.rounded_rectangle([0,0,size,size], radius=size//5, fill='#4F7EF7')
    # Draw a simple phone emoji representation
    ph_w = int(size*0.35)
    ph_h = int(size*0.55)
    x = (size - ph_w)//2
    y = (size - ph_h)//2
    draw.rounded_rectangle([x,y,x+ph_w,y+ph_h], radius=ph_w//6, fill='white')
    # Screen
    sx = x + ph_w//8
    sy = y + ph_h//8
    sw = ph_w - ph_w//4
    sh = ph_h - ph_h//3
    draw.rectangle([sx,sy,sx+sw,sy+sh], fill='#dbeafe')
    # Home button
    hb = ph_w//5
    draw.ellipse([x+ph_w//2-hb//2, y+ph_h-ph_h//6-hb//2, x+ph_w//2+hb//2, y+ph_h-ph_h//6+hb//2], fill='#4F7EF7')
    img.save(f'icon-{size}.png')
    print(f'Created icon-{size}.png')
