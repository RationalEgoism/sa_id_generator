from PIL import Image, ImageDraw, ImageFont

img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# На основе тестов координат:
# - y=500 находится на уровне M/Nationality
# - Identity Number находится ниже, примерно y=590-600
x = 330
y = 595

try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
except:
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 38)
    except:
        font = ImageFont.load_default()

# Добавляем "123" чёрным цветом
text = "123"
draw.text((x, y), text, fill=(0, 0, 0), font=font)

img.save('template_with_id_final.png')
print(f"✓ Готово!")
print(f"✓ ID карта сохранена: template_with_id_final.png")
print(f"✓ Номер '{text}' добавлен под поле 'Identity Number:' на координаты ({x}, {y})")
