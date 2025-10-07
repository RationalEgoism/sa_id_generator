from PIL import Image, ImageDraw, ImageFont
import time

# Открываем изображение
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# ПРАВИЛЬНЫЕ координаты - Identity Number находится гораздо ниже!
# Основываясь на отладке: нужно y около 560-570 для самого поля Identity Number
x = 330
y = 560  # координата для текста под "Identity Number:"

print(f"Размер изображения: {img.size}")
print(f"Добавляю '123' на координаты: x={x}, y={y}")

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

output_path = f'final_id_card.png'
img.save(output_path)
print(f"✓ Готово! Изображение: {output_path}")

