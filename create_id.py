from PIL import Image, ImageDraw, ImageFont

# Открываем template
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# ПРАВИЛЬНЫЕ координаты на основе тестирования
# Identity Number поле находится на y≈540
x = 330
y = 540

try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
except:
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 38)  
    except:
        font = ImageFont.load_default()

# Добавляем "123"
text = "123"
draw.text((x, y), text, fill=(0, 0, 0), font=font)

# Сохраняем
img.save('id_card_final.png')
print(f"✓ Готово! ID карта с номером сохранена: id_card_final.png")
print(f"✓ Номер '{text}' добавлен на позицию ({x}, {y})")

