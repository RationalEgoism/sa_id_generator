from PIL import Image, ImageDraw, ImageFont

img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# ПРАВИЛЬНЫЕ координаты на основе сетки:
# Identity Number заголовок на y=650
# Место для номера под ним на y=710
x = 410
y = 710

try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
except:
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 38)
    except:
        font = ImageFont.load_default()

text = "123"
draw.text((x, y), text, fill=(0, 0, 0), font=font)

img.save('id_card_with_number.png')
print(f"✓ Готово! ID карта сохранена: id_card_with_number.png")
print(f"✓ Номер '123' добавлен под 'Identity Number:' на координаты ({x}, {y})")

