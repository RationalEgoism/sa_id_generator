from PIL import Image, ImageDraw, ImageFont

img = Image.open('template.png')
draw = ImageDraw.Draw(img)

try:
    font_small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 20)
except:
    font_small = ImageFont.load_default()

# Рисуем точки с координатами вдоль левой стороны
y_coords = [250, 300, 350, 400, 450, 500, 540, 560, 580, 600, 620, 650, 700]

for y in y_coords:
    # Красная точка
    draw.ellipse([325, y-3, 335, y+3], fill=(255, 0, 0))
    # Подпись координаты
    draw.text((340, y-10), f"y={y}", fill=(255, 0, 0), font=font_small)

img.save('grid_coordinates.png')
print("✓ Сетка координат создана: grid_coordinates.png")
print("\nОтмеченные y-координаты:")
for y in y_coords:
    print(f"  - y={y}")

