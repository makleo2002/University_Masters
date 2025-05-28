import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy.signal import convolve2d

# Загрузка и перевод в ч/б
img = Image.open('images/img.png').convert('L')
arr = np.asarray(img)

# Это фильтр Собеля по Х, он выделяет резкие изменения по горизонтали (т.е. вертикальные линии).
# Центр фильтра — ноль, чтобы не учитывать саму точку, а только разницу слева и справа.
# Верх и низ тоже участвуют, но с меньшим весом — для усиления центральной строки.
kernel_vert = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
])

# Это фильтр Собеля по Y.
# Он ищет изменения сверху вниз — т.е. горизонтальные линии.
# Верхняя часть — отрицательная, нижняя — положительная,
# чтобы выделить резкий переход между строками.
kernel_horz = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
])

# Это диагональный фильтр (направление юго-восток)
# Положительные значения расположены по диагонали сверху-слева → вниз-направо.
# Отрицательные — в остальных местах, чтобы «подавить» влияние других направлений.
# Он усиливает те участки, где есть граница именно под углом 45° в нужную сторону.
kernel_diag = np.array([
    [ 2, -1, -1],
    [-1,  2, -1],
    [-1, -1,  2]
])

# Свёртки
filtered_vert = convolve2d(arr, kernel_vert, mode='same', boundary='symm')
filtered_horz = convolve2d(arr, kernel_horz, mode='same', boundary='symm')
filtered_diag = convolve2d(arr, kernel_diag, mode='same', boundary='symm')

def show_img(title, data):
    plt.figure()
    plt.imshow(np.abs(data), cmap='gray')
    plt.title(title)
    plt.axis("off")
    plt.show()

show_img("Оригинал", arr)
show_img("Вертикальные границы", filtered_vert)
show_img("Горизонтальные границы", filtered_horz)
show_img("Диагональные границы (↘)", filtered_diag)
