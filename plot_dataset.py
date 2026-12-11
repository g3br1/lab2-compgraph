"""
Лабораторна робота №2.
Відображення точок датасету на координатній площині та збереження
результату у графічний файл.

Бібліотека: Pillow (PIL) — Image, ImageDraw.
Запуск:  python plot_dataset.py [вхідний_файл] [вихідний_файл]
За замовчуванням: DS4.txt -> result.png
"""
import sys
from PIL import Image, ImageDraw
from pathlib import Path

CANVAS_WIDTH = 960
CANVAS_HEIGHT = 540
BACKGROUND = "white"
POINT_COLOR = "black"
DIR = Path(__file__).resolve().parent

def read_dataset(path):
    """Зчитує файл, кожен рядок якого містить два цілі числа: X та Y."""
    points = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            parts = line.split()
            if not parts:
                continue  # порожні рядки пропускаємо
            if len(parts) != 2:
                raise ValueError(f"Рядок {line_no}: очікувалось 2 числа, отримано {parts}")
            points.append((int(parts[0]), int(parts[1])))
    return points


def to_canvas(x, y, height=CANVAS_HEIGHT):
    """Перехід від математичних координат (0;0 — нижній лівий кут, Y вгору)
    до координат зображення (0;0 — верхній лівий кут, Y вниз)."""
    return x, height - 1 - y


def draw_points(points, width=CANVAS_WIDTH, height=CANVAS_HEIGHT):
    """Створює полотно заданого розміру і наносить на нього точки."""
    image = Image.new("RGB", (width, height), BACKGROUND)
    draw = ImageDraw.Draw(image)
    canvas_points = [to_canvas(x, y, height) for x, y in points]
    draw.point(canvas_points, fill=POINT_COLOR)
    return image


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DIR / "DS4.txt"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else DIR / "result.png"

    points = read_dataset(src)
    image = draw_points(points)
    image.save(dst)
    print(f"Зчитано точок: {len(points)}; збережено у {dst} "
          f"({CANVAS_WIDTH}x{CANVAS_HEIGHT})")


if __name__ == "__main__":
    main()
