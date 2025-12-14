#pip install pillow

from PIL import Image, ImageDraw, ImageFont
import os

def add_watermark(input_image_path, output_image_path, watermark_text, font_path=None, font_size=120, opacity=1.0, position=(10, 10)):
    img = Image.open(input_image_path).convert("RGBA")
    draw = ImageDraw.Draw(img)

    # Use a default font if not provided, or load the specified font
    try:
        font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
    except IOError:
        print(f"Warning: Could not load font from {font_path}. Using default font.")
        font = ImageFont.load_default()

    # Create a transparent overlay for the watermark
    watermark_layer = Image.new("RGBA", img.size, (255, 255, 255, 0))
    draw_watermark = ImageDraw.Draw(watermark_layer)

    # Calculate text size and position using textbbox (replaces deprecated textsize)
    bbox = draw_watermark.textbbox((0, 0), watermark_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Position the watermark (e.g., bottom right)
    x = img.width - text_width - 10
    y = img.height - text_height - 10

    # Add the watermark text to the overlay
    draw_watermark.text((x, y), watermark_text, font=font, fill=(255, 255, 255, int(255 * opacity)))

    # Combine the image and the watermark overlay
    out = Image.alpha_composite(img, watermark_layer)
    out.save(output_image_path)

# Define input and output directories
input_dir = "input_dir"
output_dir = "output_dir"

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Example usage
image_name = "img1.png"
input_image_path = os.path.join(input_dir, image_name)
output_image_path = os.path.join(output_dir, f"watermarked_{image_name}")
watermark_text = "@Med-Ali"

add_watermark(input_image_path, output_image_path, watermark_text)
print(f"Watermark added to {image_name} and saved as watermarked_{image_name} in {output_dir}")