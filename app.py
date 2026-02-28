import cv2
import sys
import tkinter as tk

# Проверка аргументов командной строки
if len(sys.argv) < 2:
    print("Использование: python app.py <источник видео>")
    sys.exit(1)

source = sys.argv[1]

# Определяем источник видео
if source.isdigit():
    cap = cv2.VideoCapture(int(source))
else:
    cap = cv2.VideoCapture(source)

if not cap.isOpened():
    print("Ошибка открытия видео")
    sys.exit(1)

# Список точек (координаты кликов)
rectangles = []

# Размер прямоугольника
RECT_SIZE = 40


# Обработчик мыши
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        rectangles.append((x, y))


cv2.namedWindow("Video")
cv2.setMouseCallback("Video", mouse_callback)

# Создание окна tkinter
root = tk.Tk()
root.title("Управление")

def quit_app():
    cap.release()
    cv2.destroyAllWindows()
    root.destroy()

btn = tk.Button(root, text="Выход (Q)", command=quit_app)
btn.pack()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Рисуем прямоугольники
    for (x, y) in rectangles:
        top_left = (x - RECT_SIZE // 2, y - RECT_SIZE // 2)
        bottom_right = (x + RECT_SIZE // 2, y + RECT_SIZE // 2)
        cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)

    cv2.imshow("Video", frame)

    key = cv2.waitKey(1) & 0xFF

    # Очистка по C или c
    if key == ord('c') or key == ord('C'):
        rectangles.clear()

    # Выход по Q или q
    if key == ord('q') or key == ord('Q'):
        break

    # Обновление tkinter
    root.update()

cap.release()
cv2.destroyAllWindows()
root.destroy()