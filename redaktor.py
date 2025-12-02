import cv2
import numpy as np
import random

def load_image():
    filename = input("Введите имя файла картинки (1.jpg): ")

    # Пробуем загрузить картинку
    try:
        img = cv2.imread(filename)
        if img is None:
            print("Ошибка! Не удалось загрузить картинку. Проверьте имя файла.")
            return None
    except Exception as e:
        print(f"Произошла ошибка при загрузке: {e}")
        return None

    # Выводим параметры картинки
    height = img.shape[0]
    width = img.shape[1]
    depth = img.shape[2] if len(img.shape) == 3 else 1

    print(f"параметры изображения")
    print(f"высота: {height} пикселей")
    print(f"ширина: {width} пикселей")
    print(f"шлубина цвета: {depth} канала")
    print(f"тип данных: {img.dtype}")

    return img


def make_black_white(img):
    height, width, depth = img.shape
    result = np.zeros((height, width, depth), dtype=np.uint8)

    for i in range(height):
        for j in range(width):
            pixel = img[i, j]
            avg = (int(pixel[0]) + int(pixel[1]) + int(pixel[2])) // 3
            result[i, j] = [avg, avg, avg]

    return result

def flip_vertical(img):
    height, width, depth = img.shape
    result = np.zeros((height, width, depth), dtype=np.uint8)

    for i in range(height):
        row = img[i, :, :]
        result[i, :, :] = row[::-1, :]

    return result

def flip_horizontal(img):
    height, width, depth = img.shape
    result = np.zeros((height, width, depth), dtype=np.uint8)

    for i in range(height):
        original_row = img[i, :, :]
        mirrored_i = height - 1 - i
        result[mirrored_i, :, :] = original_row

    return result

def draw_random_square(img):
    height, width, depth = img.shape

    colors = {
        'красный': [0, 0, 255],
        'зеленый': [0, 255, 0],
        'синий': [255, 0, 0],
        'желтый': [0, 255, 255],
        'белый': [255, 255, 255],
        'черный': [0, 0, 0]
    }

    color_names = list(colors.keys())
    chosen_color = random.choice(color_names)
    color_value = colors[chosen_color]

    print(f"выбран цвет: {chosen_color}")

    square_size = min(height, width) // 5
    x = random.randint(0, width - square_size)
    y = random.randint(0, height - square_size)

    result = img.copy()

    for i in range(y, y + square_size):
        if i >= height:
            break
        for j in range(x, x + square_size):
            if j >= width:
                break
            result[i, j] = color_value

    return result


def add_noise(img):
    height, width, depth = img.shape
    result = img.copy()

    total_pixels = height * width
    noise_pixels = total_pixels // 10

    # Добавляем шум
    for _ in range(noise_pixels):
        i = random.randint(0, height - 1)
        j = random.randint(0, width - 1)

        random_color = [
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        ]

        result[i, j] = random_color

    return result


# Главная функция
def main():
    print("обработка изображений")
    print("программа загружает изображение и применяет эффекты")


    img = None
    while img is None:
        img = load_image()

    current_img = img.copy()

    while True:
        print("что вы хотите сделать?")
        print("1-применить эффект")
        print("2-сохранить изображение")
        print("3-выйти из программы")

        choice = input("1/2/3?")

        if choice == "1":
            print("Выбор эффекта")
            print("1-сделать черно-белым")
            print("2-отразить по горизонтали")
            print("3-нарисовать случайный квадрат")
            print("4-дбоавить шум")

            effect_choice = input("выберите эффект): ")

            if effect_choice == "1":
                current_img = make_black_white(current_img)
                print("применен эффект: черно-белое изображение")
            elif effect_choice == "2":
                current_img = flip_horizontal(current_img)
                print("применен эффект: отражение по горизонтали")
            elif effect_choice == "3":
                current_img = draw_random_square(current_img)
                print("применен эффект: нарисован случайный квадрат")
            elif effect_choice == "4":
                current_img = add_noise(current_img)
                print("применен эффект: добавлен шум")
            else:
                print("некорректный выбор!")

            cv2.imshow('результат', current_img)
            cv2.waitKey(1)

        elif choice == "2":
            saved = False
            while not saved:
                filename = input("введите имя для сохранения (например, result.jpg): ")

                # Проверяем расширение
                if not filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                    print("ошибка! Используйте расширения .png, .jpg или .jpeg")
                    continue

                try:
                    cv2.imwrite(filename, current_img)
                    print(f"Изображение успешно сохранено как {filename}")
                    saved = True
                except Exception as e:
                    print(f"Ошибка при сохранении: {e}")
                    print("Попробуйте другое имя файла")

        elif choice == "3":
            print("Выход из программы...")
            break
        else:
            print("Неверный выбор! Пожалуйста, введите 1, 2 или 3")

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()