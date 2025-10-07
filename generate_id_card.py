from PIL import Image, ImageDraw, ImageFont
import random

def calculate_luhn_checksum(id_without_checksum):
    """Вычисляет контрольную цифру по алгоритму Luhn"""
    # Преобразуем в список цифр
    digits = [int(d) for d in str(id_without_checksum)]
    
    # Проходим справа налево, удваиваем каждую вторую цифру
    for i in range(len(digits) - 1, -1, -2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9
    
    # Суммируем все цифры
    total = sum(digits)
    
    # Контрольная цифра - это число, которое нужно добавить к сумме, чтобы получить число, кратное 10
    checksum = (10 - (total % 10)) % 10
    return checksum

def generate_sa_id_number(birth_date, gender='M'):
    """
    Генерирует южноафриканский ID номер
    birth_date: строка в формате 'YYMMDD' (например, '021002' для 02 Oct 2002)
    gender: 'M' для мужчин (5000-9999), 'F' для женщин (0000-4999)
    """
    # Первые 6 цифр - дата рождения
    date_part = birth_date
    
    # Следующие 4 цифры - порядковый номер (определяет пол)
    if gender == 'M':
        sequence = random.randint(5000, 9999)
    else:
        sequence = random.randint(0, 4999)
    
    # Цифра гражданства (0 - гражданин ЮАР, 1 - постоянный резидент)
    citizenship = '0'
    
    # Обычно 8 или 9
    race_digit = random.choice(['8', '9'])
    
    # Формируем ID без контрольной цифры
    id_without_checksum = f"{date_part}{sequence:04d}{citizenship}{race_digit}"
    
    # Вычисляем контрольную цифру
    checksum = calculate_luhn_checksum(id_without_checksum)
    
    # Полный ID номер
    full_id = f"{id_without_checksum}{checksum}"
    
    return full_id

# Генерируем ID номер для даты рождения 02 Oct 2002 (мужчина)
id_number = generate_sa_id_number('021002', 'M')

print(f"Сгенерированный ID номер: {id_number}")

# Открываем изображение и рисуем
img = Image.open('template.png')
draw = ImageDraw.Draw(img)

# Координаты для размещения ID номера
x = 410
y = 710

try:
    # Используем Arial Bold из проекта
    font = ImageFont.truetype("Arial_Bold.ttf", 38)
except:
    # Резервный вариант - системный шрифт
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
    except:
        font = ImageFont.load_default()

# Добавляем ID номер на карту
draw.text((x, y), id_number, fill=(0, 0, 0), font=font)

img.save('id_card_with_number.png')
print(f"✓ Готово! ID карта сохранена: id_card_with_number.png")
print(f"✓ ID номер '{id_number}' добавлен на координаты ({x}, {y})")
