from PIL import Image, ImageDraw, ImageFont

img = Image.open('template.png')
draw = ImageDraw.Draw(img)

try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 50)
except:
    font = ImageFont.load_default()

# Тест 1: правый верхний угол
draw.text((1200, 200), "TEST1", fill=(255, 0, 0), font=font)

# Тест 2: центр изображения
draw.text((800, 500), "TEST2", fill=(0, 255, 0), font=font)

# Тест 3: внизу слева  
draw.text((100, 900), "TEST3", fill=(0, 0, 255), font=font)

img.save('coordinate_test.png')
print("✓ Тест координат сохранён: coordinate_test.png")

