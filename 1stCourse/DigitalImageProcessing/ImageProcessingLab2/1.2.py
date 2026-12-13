import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy.signal import convolve2d

# Загрузка изображения и преобразование в оттенки серого
img = Image.open('images/operator.png').convert('L')
img_array = np.array(img)

# Фильтр 3x3, все коэффициенты = 1
blur_kernel = np.ones((3, 3))

# Первый проход
img_blur1 = convolve2d(img_array, blur_kernel, mode='same', boundary='symm')
# Второй проход
img_blur2 = convolve2d(img_blur1, blur_kernel, mode='same', boundary='symm')
# Третий проход
img_blur3 = convolve2d(img_blur2, blur_kernel, mode='same', boundary='symm')

# Визуализация результатов
fig, axs = plt.subplots(1, 4, figsize=(18, 5))
axs[0].imshow(img_array, cmap='gray')
axs[0].set_title("Оригинал")

axs[1].imshow(img_blur1, cmap='gray')
axs[1].set_title("После 1-й свёртки")

axs[2].imshow(img_blur2, cmap='gray')
axs[2].set_title("После 2-й свёртки")

axs[3].imshow(img_blur3, cmap='gray')
axs[3].set_title("После 3-й свёртки")

for ax in axs:
    ax.axis('off')
plt.tight_layout()
plt.show()
