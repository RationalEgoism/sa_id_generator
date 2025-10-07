from PIL import Image, ImageDraw
import time

# Открываем изображение и анализируем
img = Image.open('template.png')
draw = ImageDraw.Draw(img)
width, height = img.size

print(f"Размеры изображения: {width} x {height}")
print("\nАнализ расположения на основе визуального осмотра:")
print("Левая колонка с полями начинается примерно с x=330")
print("\nВертикальное расположение (приблизительно):")
print("- Surname: y ≈ 250")
print("- Names: y ≈ 340") 
print("- Sex: y ≈ 390")
print("- M (значение Sex): y ≈ 420")
print("- Nationality: y ≈ 470")
print("- RSA (значение Nationality): y ≈ 500")
print("- Identity Number (зелёный заголовок): y ≈ 540-550")
print("- Место для ID номера: y ≈ 570-590")

# Попробуем несколько вариантов
test_coords = [
    (330, 555),
    (330, 565),  
    (330, 575),
]

print("\nДобавляю тестовые маркеры на разные позиции...")

for i, (x, y) in enumerate(test_coords):
    # Маленький цветной круг
    color = [(255,0,0), (0,255,0), (0,0,255)][i]
    draw.ellipse([x-3, y-3, x+3, y+3], fill=color)
    
output_path = f'test_positions_{int(time.time())}.png'
img.save(output_path)
print(f"\n✓ Тестовое изображение сохранено: {output_path}")
print("Красная точка: (330, 555)")
print("Зелёная точка: (330, 565)")
print("Синяя точка: (330, 575)")

