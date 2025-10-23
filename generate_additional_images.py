#!/usr/bin/env python3
"""
Generate additional hairstyle images for more variety
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

def create_additional_hairstyles():
    """Create additional hairstyle variations"""
    
    os.makedirs('static/images/hairstyles', exist_ok=True)
    
    # Additional hairstyles with different characteristics
    additional_styles = [
        ('curly-bob', 'Curly Bob'),
        ('straight-layers', 'Straight Layers'),
        ('wavy-bob', 'Wavy Bob'),
        ('asymmetrical-cut', 'Asymmetrical Cut'),
        ('blunt-bob', 'Blunt Bob'),
        ('shag-cut', 'Shag Cut'),
    ]
    
    print("Generating additional hairstyle images...")
    
    for filename, display_name in additional_styles:
        img = Image.new('RGB', (300, 200), (250, 250, 250))
        draw = ImageDraw.Draw(img)
        
        center_x, center_y = 150, 100
        
        # Professional gradient background
        for y in range(200):
            ratio = y / 200
            r = int(250 - (250 - 240) * ratio)
            g = int(250 - (250 - 240) * ratio)
            b = int(250 - (250 - 240) * ratio)
            draw.line([(0, y), (300, y)], fill=(r, g, b))
        
        # Face
        face_color = (253, 188, 180)
        draw.ellipse([center_x - 35, center_y - 15, center_x + 35, center_y + 25], fill=face_color, outline=(200, 150, 140))
        
        # Hair color
        hair_color = (101, 67, 33)
        highlight_color = (139, 100, 60)
        
        if 'curly' in filename:
            # Curly hairstyle
            draw.ellipse([center_x - 60, center_y - 35, center_x + 60, center_y + 15], fill=hair_color)
            # Curly texture
            for i in range(8):
                angle = i * 45
                x = center_x + 30 * math.cos(math.radians(angle))
                y = center_y + 20 * math.sin(math.radians(angle))
                draw.ellipse([x - 8, y - 8, x + 8, y + 8], fill=hair_color)
                
        elif 'straight' in filename:
            # Straight layered hair
            draw.ellipse([center_x - 65, center_y - 40, center_x + 65, center_y + 20], fill=hair_color)
            draw.ellipse([center_x - 60, center_y - 45, center_x + 60, center_y + 15], fill=hair_color)
            # Straight lines
            for i in range(6):
                y_pos = center_y - 20 + i * 6
                draw.line([center_x - 50, y_pos, center_x + 50, y_pos], fill=(80, 50, 25), width=1)
                
        elif 'wavy' in filename:
            # Wavy bob
            draw.ellipse([center_x - 60, center_y - 35, center_x + 60, center_y + 15], fill=hair_color)
            # Wavy texture
            for i in range(5):
                y_pos = center_y - 25 + i * 8
                draw.arc([center_x - 50, y_pos - 5, center_x + 50, y_pos + 5], 0, 180, fill=(80, 50, 25), width=2)
                
        elif 'asymmetrical' in filename:
            # Asymmetrical cut
            draw.ellipse([center_x - 70, center_y - 35, center_x + 50, center_y + 15], fill=hair_color)
            draw.ellipse([center_x - 65, center_y - 40, center_x + 45, center_y + 10], fill=hair_color)
            # Asymmetrical side
            draw.ellipse([center_x - 75, center_y - 25, center_x - 45, center_y + 5], fill=hair_color)
            
        elif 'blunt' in filename:
            # Blunt bob
            draw.ellipse([center_x - 60, center_y - 35, center_x + 60, center_y + 15], fill=hair_color)
            draw.ellipse([center_x - 55, center_y - 40, center_x + 55, center_y + 10], fill=hair_color)
            # Blunt ends
            draw.rectangle([center_x - 55, center_y + 10, center_x + 55, center_y + 15], fill=hair_color)
            
        elif 'shag' in filename:
            # Shag cut
            draw.ellipse([center_x - 65, center_y - 40, center_x + 65, center_y + 20], fill=hair_color)
            # Shaggy layers
            draw.ellipse([center_x - 60, center_y - 45, center_x + 60, center_y + 15], fill=hair_color)
            draw.ellipse([center_x - 55, center_y - 50, center_x + 55, center_y + 10], fill=hair_color)
            # Textured ends
            for i in range(10):
                x_pos = center_x - 50 + i * 10
                draw.line([x_pos, center_y + 15, x_pos + 5, center_y + 20], fill=(80, 50, 25), width=1)
        
        # Add highlights
        draw.ellipse([center_x - 40, center_y - 30, center_x + 40, center_y - 10], fill=highlight_color)
        
        # Add style name
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 14)
        except:
            try:
                font = ImageFont.truetype("arial.ttf", 14)
            except:
                font = ImageFont.load_default()
        
        text = display_name
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_x = (300 - text_width) // 2
        text_y = 175
        
        # Text shadow
        draw.text((text_x + 1, text_y + 1), text, fill=(0, 0, 0), font=font)
        # Text
        draw.text((text_x, text_y), text, fill=(51, 51, 51), font=font)
        
        # Save image
        filepath = f'static/images/hairstyles/{filename}.jpg'
        img.save(filepath, 'JPEG', quality=90)
        print(f"Created: {filepath}")

if __name__ == '__main__':
    create_additional_hairstyles()
    print("\nAdditional hairstyle images generated successfully!")
