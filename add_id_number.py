from PIL import Image, ImageDraw, ImageFont
import os

# Открываем изображение
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# Координаты для размещения текста (под полем Identity Number)
# Примерные координаты на основе изображения  
x = 330  # горизонтальная позиция
y = 580  # вертикальная позиция (под "Identity Number:")

# Пытаемся использовать системный шрифт
try:
    # Для macOS пробуем Arial или другой системный шрифт
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 36)
except:
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
    except:
        # Если не нашли шрифт, используем стандартный
        font = ImageFont.load_default()

# Добавляем текст "123" чёрным цветом
text = "123"
draw.text((x, y), text, fill=(0, 0, 0), font=font)

# Сохраняем результат
output_path = 'result.png'
img.save(output_path)
print(f"Изображение сохранено как {output_path}")
print(f"ID номер '{text}' добавлен в позицию ({x}, {y})")

