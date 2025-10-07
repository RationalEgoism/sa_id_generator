from PIL import Image

# Открываем изображение
img = Image.open('template.png')
width, height = img.size

print(f"Размеры изображения: {width} x {height}")
print("\nПримерные координаты полей на карте:")
print("- Surname (RIKHOTSO): примерно y=250")
print("- Names (NATIVE RIXAKA): примерно y=340")
print("- Sex (M): примерно y=420")
print("- Nationality (RSA): примерно y=490")
print("- Identity Number (заголовок): примерно y=540")
print("- Место для ID номера: примерно y=570-590")
print("- Date of Birth: примерно y=650")

print("\nДля текста '123' под 'Identity Number:' нужны координаты:")
print("x = 330 (начало после левого поля)")
print("y = 570 (прямо под зелёным текстом 'Identity Number:')")

