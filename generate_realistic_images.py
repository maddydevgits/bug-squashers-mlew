#!/usr/bin/env python3
"""
Generate realistic hairstyle images for the Smart Hair Comb application
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

def create_realistic_hairstyle(name, size=(300, 200)):
    """Create a realistic hairstyle image"""
    
    # Create image with professional background
    img = Image.new('RGB', size, (250, 250, 250))
    draw = ImageDraw.Draw(img)
    
    # Draw professional gradient background
    for y in range(size[1]):
        ratio = y / size[1]
        r = int(250 - (250 - 240) * ratio)
        g = int(250 - (250 - 240) * ratio)
        b = int(250 - (250 - 240) * ratio)
        draw.line([(0, y), (size[0], y)], fill=(r, g, b))
    
    center_x, center_y = size[0] // 2, size[1] // 2
    
    # Define hair colors
    hair_colors = {
        'layered-bob': (101, 67, 33),      # Dark brown
        'long-layers': (139, 69, 19),      # Saddle brown
        'pixie-cut': (160, 82, 45),        # Sienna
        'classic-cut': (101, 67, 33),      # Dark brown
        'modern-bob': (139, 69, 19),       # Saddle brown
        'face-framing': (160, 82, 45),     # Sienna
    }
    
    hair_color = hair_colors.get(name, (101, 67, 33))
    face_color = (253, 188, 180)  # Light skin tone
    
    if 'bob' in name.lower() or 'layered' in name.lower():
        # Layered Bob - More realistic
        # Face outline
        draw.ellipse([center_x - 35, center_y - 15, center_x + 35, center_y + 25], fill=face_color, outline=(200, 150, 140))
        
        # Bob hairstyle - layered and textured
        # Main bob shape
        draw.ellipse([center_x - 65, center_y - 35, center_x + 65, center_y + 15], fill=hair_color)
        
        # Layered sections
        draw.ellipse([center_x - 60, center_y - 40, center_x + 60, center_y + 10], fill=hair_color)
        draw.ellipse([center_x - 55, center_y - 45, center_x + 55, center_y + 5], fill=hair_color)
        
        # Side sections
        draw.ellipse([center_x - 70, center_y - 25, center_x - 40, center_y + 5], fill=hair_color)
        draw.ellipse([center_x + 40, center_y - 25, center_x + 70, center_y + 5], fill=hair_color)
        
        # Bangs
        draw.ellipse([center_x - 30, center_y - 50, center_x + 30, center_y - 20], fill=hair_color)
        
        # Hair texture lines
        for i in range(5):
            y_pos = center_y - 30 + i * 8
            draw.arc([center_x - 50, y_pos - 5, center_x + 50, y_pos + 5], 0, 180, fill=(80, 50, 25), width=1)
        
    elif 'long' in name.lower():
        # Long Layers - Flowing and elegant
        # Face outline
        draw.ellipse([center_x - 35, center_y - 15, center_x + 35, center_y + 25], fill=face_color, outline=(200, 150, 140))
        
        # Long layered hair - flowing down
        # Main hair mass
        draw.ellipse([center_x - 75, center_y - 50, center_x + 75, center_y + 30], fill=hair_color)
        
        # Long flowing sections
        draw.ellipse([center_x - 70, center_y - 45, center_x + 70, center_y + 25], fill=hair_color)
        draw.ellipse([center_x - 65, center_y - 40, center_x + 65, center_y + 20], fill=hair_color)
        
        # Side flowing hair
        draw.ellipse([center_x - 80, center_y - 30, center_x - 45, center_y + 20], fill=hair_color)
        draw.ellipse([center_x + 45, center_y - 30, center_x + 80, center_y + 20], fill=hair_color)
        
        # Face-framing layers
        draw.ellipse([center_x - 40, center_y - 35, center_x - 20, center_y + 10], fill=hair_color)
        draw.ellipse([center_x + 20, center_y - 35, center_x + 40, center_y + 10], fill=hair_color)
        
        # Hair flow lines
        for i in range(8):
            y_pos = center_y - 20 + i * 6
            draw.arc([center_x - 60, y_pos - 3, center_x + 60, y_pos + 3], 0, 180, fill=(80, 50, 25), width=1)
        
    elif 'pixie' in name.lower():
        # Pixie Cut - Short and chic
        # Face outline
        draw.ellipse([center_x - 35, center_y - 15, center_x + 35, center_y + 25], fill=face_color, outline=(200, 150, 140))
        
        # Short pixie cut
        # Main short hair
        draw.ellipse([center_x - 50, center_y - 30, center_x + 50, center_y + 10], fill=hair_color)
        
        # Short layered sections
        draw.ellipse([center_x - 45, center_y - 35, center_x + 45, center_y + 5], fill=hair_color)
        draw.ellipse([center_x - 40, center_y - 40, center_x + 40, center_y], fill=hair_color)
        
        # Side sections
        draw.ellipse([center_x - 55, center_y - 20, center_x - 35, center_y + 5], fill=hair_color)
        draw.ellipse([center_x + 35, center_y - 20, center_x + 55, center_y + 5], fill=hair_color)
        
        # Short bangs
        draw.ellipse([center_x - 25, center_y - 45, center_x + 25, center_y - 25], fill=hair_color)
        
        # Texture for short hair
        for i in range(3):
            y_pos = center_y - 20 + i * 8
            draw.arc([center_x - 35, y_pos - 3, center_x + 35, y_pos + 3], 0, 180, fill=(80, 50, 25), width=1)
        
    else:
        # Classic Cut - Versatile and professional
        # Face outline
        draw.ellipse([center_x - 35, center_y - 15, center_x + 35, center_y + 25], fill=face_color, outline=(200, 150, 140))
        
        # Classic layered cut
        draw.ellipse([center_x - 60, center_y - 35, center_x + 60, center_y + 15], fill=hair_color)
        draw.ellipse([center_x - 55, center_y - 40, center_x + 55, center_y + 10], fill=hair_color)
        
        # Side sections
        draw.ellipse([center_x - 65, center_y - 25, center_x - 40, center_y + 5], fill=hair_color)
        draw.ellipse([center_x + 40, center_y - 25, center_x + 65, center_y + 5], fill=hair_color)
        
        # Soft bangs
        draw.ellipse([center_x - 30, center_y - 45, center_x + 30, center_y - 25], fill=hair_color)
        
        # Classic texture
        for i in range(4):
            y_pos = center_y - 25 + i * 8
            draw.arc([center_x - 45, y_pos - 3, center_x + 45, y_pos + 3], 0, 180, fill=(80, 50, 25), width=1)
    
    # Add highlights for realism
    highlight_color = (139, 100, 60)  # Lighter hair color for highlights
    
    # Add some highlights
    if 'bob' in name.lower() or 'layered' in name.lower():
        draw.ellipse([center_x - 45, center_y - 30, center_x + 45, center_y - 10], fill=highlight_color)
    elif 'long' in name.lower():
        draw.ellipse([center_x - 55, center_y - 35, center_x + 55, center_y - 15], fill=highlight_color)
    elif 'pixie' in name.lower():
        draw.ellipse([center_x - 35, center_y - 25, center_x + 35, center_y - 15], fill=highlight_color)
    else:
        draw.ellipse([center_x - 40, center_y - 30, center_x + 40, center_y - 10], fill=highlight_color)
    
    # Add style name with better typography
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 14)
    except:
        try:
            font = ImageFont.truetype("arial.ttf", 14)
        except:
            font = ImageFont.load_default()
    
    text = name.replace('-', ' ').title()
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_x = (size[0] - text_width) // 2
    text_y = size[1] - 25
    
    # Text shadow
    draw.text((text_x + 1, text_y + 1), text, fill=(0, 0, 0), font=font)
    # Text
    draw.text((text_x, text_y), text, fill=(51, 51, 51), font=font)
    
    return img

def main():
    """Generate all realistic hairstyle images"""
    
    # Create directory if it doesn't exist
    os.makedirs('static/images/hairstyles', exist_ok=True)
    
    # Define hairstyles to create
    hairstyles = [
        'layered-bob',
        'long-layers', 
        'pixie-cut',
        'classic-cut',
        'modern-bob',
        'face-framing',
    ]
    
    print("Generating realistic hairstyle images...")
    
    for name in hairstyles:
        img = create_realistic_hairstyle(name)
        filename = f'static/images/hairstyles/{name}.jpg'
        img.save(filename, 'JPEG', quality=90)
        print(f"Created: {filename}")
    
    print("\nAll realistic hairstyle images generated successfully!")
    print("These images now show proper haircut styles with realistic details.")

if __name__ == '__main__':
    main()
