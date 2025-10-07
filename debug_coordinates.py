from PIL import Image, ImageDraw, ImageFont
import time

# Открываем изображение
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# Рисуем несколько красных точек и номеров для ориентации
test_points = [
    (330, 470, "1"),  # примерно на уровне Nationality
    (330, 540, "2"),  # примерно на уровне заголовка Identity Number
    (330, 580, "3"),  # под Identity Number
    (330, 620, "4"),  # ещё ниже
]

try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 30)
except:
    font = ImageFont.load_default()

for x, y, label in test_points:
    # Рисуем красный круг
    draw.ellipse([x-5, y-5, x+5, y+5], fill=(255, 0, 0))
    # Пишем номер рядом
    draw.text((x+10, y-10), label, fill=(255, 0, 0), font=font)
    print(f"Точка {label}: ({x}, {y})")

output_path = f'debug_{int(time.time())}.png'
img.save(output_path)
print(f"\n✓ Отладочное изображение сохранено: {output_path}")

