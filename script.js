// Функция вычисления контрольной суммы по алгоритму Luhn
function calculateLuhnChecksum(idWithoutChecksum) {
    const digits = idWithoutChecksum.split('').map(Number);

    // Проходим справа налево, удваиваем каждую вторую цифру
    for (let i = digits.length - 1; i >= 0; i -= 2) {
        digits[i] *= 2;
        if (digits[i] > 9) {
            digits[i] -= 9;
        }
    }

    // Суммируем все цифры
    const total = digits.reduce((sum, digit) => sum + digit, 0);

    // Контрольная цифра
    const checksum = (10 - (total % 10)) % 10;
    return checksum;
}

// Генерация южноафриканского ID номера
function generateSAIDNumber(birthDate = '021002', gender = 'M') {
    // Первые 6 цифр - дата рождения
    const datePart = birthDate;

    // Следующие 4 цифры - порядковый номер (определяет пол)
    let sequence;
    if (gender === 'M') {
        sequence = Math.floor(Math.random() * 5000) + 5000; // 5000-9999
    } else {
        sequence = Math.floor(Math.random() * 5000); // 0-4999
    }

    // Цифра гражданства (0 - гражданин ЮАР, 1 - постоянный резидент)
    const citizenship = '0';

    // Обычно 8 или 9
    const raceDigit = Math.random() < 0.5 ? '8' : '9';

    // Формируем ID без контрольной цифры
    const idWithoutChecksum = `${datePart}${sequence.toString().padStart(4, '0')}${citizenship}${raceDigit}`;

    // Вычисляем контрольную цифру
    const checksum = calculateLuhnChecksum(idWithoutChecksum);

    // Полный ID номер
    const fullID = `${idWithoutChecksum}${checksum}`;

    return fullID;
}

// Загрузка шрифта Arial Bold
let arialBoldFont = null;

async function loadFont() {
    try {
        const font = new FontFace('Arial Bold', 'url(Arial_Bold.ttf)');
        await font.load();
        document.fonts.add(font);
        arialBoldFont = font;
        console.log('Шрифт Arial Bold загружен');
    } catch (error) {
        console.warn('Не удалось загрузить Arial Bold, используем системный шрифт');
    }
}

// Загружаем шрифт при загрузке страницы
loadFont();

// Генерация ID карты
async function generateID() {
    const loading = document.getElementById('loading');
    const idDisplay = document.getElementById('idDisplay');
    const idNumberElement = document.getElementById('idNumber');
    const resultImage = document.getElementById('resultImage');

    // Показываем загрузку
    loading.style.display = 'block';
    idDisplay.style.display = 'none';
    resultImage.style.display = 'none';

    // Небольшая задержка для плавности
    await new Promise(resolve => setTimeout(resolve, 500));

    // Генерируем ID номер
    const idNumber = generateSAIDNumber('021002', 'M');

    // Отображаем номер
    idNumberElement.textContent = idNumber;
    idDisplay.style.display = 'block';

    // Создаем изображение с ID номером
    const canvas = document.getElementById('canvas');
    const ctx = canvas.getContext('2d');

    // Загружаем шаблон
    const templateImg = new Image();
    templateImg.crossOrigin = "anonymous";

    templateImg.onload = function () {
        // Устанавливаем размеры canvas
        canvas.width = templateImg.width;
        canvas.height = templateImg.height;

        // Рисуем шаблон
        ctx.drawImage(templateImg, 0, 0);

        // Настройка шрифта
        ctx.font = 'bold 44px Arial, sans-serif';
        ctx.fillStyle = '#000000';
        ctx.textBaseline = 'top';

        // Координаты для размещения ID номера
        const x = 410;
        const y = 710;

        // Рисуем ID номер
        ctx.fillText(idNumber, x, y);

        // Преобразуем canvas в изображение
        const dataURL = canvas.toDataURL('image/png');
        resultImage.src = dataURL;
        resultImage.style.display = 'block';

        // Скрываем загрузку
        loading.style.display = 'none';
    };

    templateImg.onerror = function () {
        console.error('Ошибка загрузки шаблона');
        loading.style.display = 'none';
        alert('Ошибка загрузки шаблона изображения');
    };

    // Загружаем шаблон
    templateImg.src = 'template.png';
}

// Генерируем ID при первой загрузке страницы
window.addEventListener('load', () => {
    // Небольшая задержка для загрузки шрифта
    setTimeout(() => {
        generateID();
    }, 500);
});

