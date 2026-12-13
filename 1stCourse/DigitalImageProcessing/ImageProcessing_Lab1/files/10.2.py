import numpy as np
# подключение библиотеки opencv
import cv2

fileName = '../Naturmort.jpg'

image = cv2.imread(fileName)

hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

red_min = np.array((0, 100, 100), np.uint8)
red_max = np.array((50, 255, 255), np.uint8)

yellow_min = np.array((20, 100, 100), np.uint8)
yellow_max = np.array((40, 255, 255), np.uint8)

red_mask = cv2.inRange(hsv_img, red_min, red_max)
yellow_mask = cv2.inRange(hsv_img, yellow_min, yellow_max)

combined_mask = cv2.bitwise_or(red_mask, yellow_mask)  # Добавляем желтые объекты


contours, hierarchy = cv2.findContours(yellow_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Перебираем найденные контуры
for icontour in contours:
    rect = cv2.minAreaRect(icontour)
    area = int(rect[1][0] * rect[1][1])

    if area > 1000:
        box = cv2.boxPoints(rect)  # Координаты вершин прямоугольника
        box = np.int32(box)
        cv2.drawContours(image, [box], -1, (255, 0, 0), 3)

contours2, hierarchy2 = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for icontour in contours2:
    rect = cv2.minAreaRect(icontour)
    area = int(rect[1][0] * rect[1][1])

    if area>1000:
        box = cv2.boxPoints(rect)  # Координаты вершин прямоугольника
        box = np.int32(box)
        cv2.drawContours(image, [box], -1, (255, 0, 0), 3)

cv2.imshow("Detected Objects", image)
cv2.waitKey(0)
cv2.destroyAllWindows()