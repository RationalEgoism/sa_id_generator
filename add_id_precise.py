from PIL import Image, ImageDraw, ImageFont
import time

# Открываем изображение
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# Более точные координаты - под "Identity Number:"
# Поле "Identity Number:" начинается примерно на x=330, y=540
# Номер должен быть под этим полем
x = 330
y = 570  # прямо под заголовком "Identity Number:"

print(f"Размер изображения: {img.size}")
print(f"Добавляю текст на координаты: x={x}, y={y}")

# Используем системный шрифт
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
except:
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 38)
    except:
        font = ImageFont.load_default()

# Добавляем текст "123" чёрным цветом
text = "123"
draw.text((x, y), text, fill=(0, 0, 0), font=font)

# Сохраняем с уникальным именем используя timestamp
output_path = f'id_card_{int(time.time())}.png'
img.save(output_path)
print(f"✓ Изображение сохранено как: {output_path}")
print(f"✓ Текст '{text}' добавлен")

