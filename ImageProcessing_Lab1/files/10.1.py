import numpy as np
# подключение библиотеки opencv
import cv2

fileName = '../Naturmort.jpg'

image = cv2.imread(fileName)

hsv_img = cv2.cvtColor( image, cv2.COLOR_BGR2HSV )

hsv_min = np.array((10, 100, 100), np.uint8)
hsv_max = np.array((30, 255, 255), np.uint8)

hsv_msk = cv2.inRange( hsv_img, hsv_min, hsv_max )

contours, hierarchy = cv2.findContours( hsv_msk,  cv2.RETR_LIST,  cv2.CHAIN_APPROX_SIMPLE)
for icontour in contours:
# ищем прямоугольник, результат записываем в rect
 rect = cv2.minAreaRect(icontour)
 area = int(rect[1][0]*rect[1][1])
if area > 500:
 box = cv2.boxPoints(rect)
 box = np.int32(box)
 cv2.drawContours( image, [box], -1,  (255,0,0),3)

# выводим итоговое изображение
cv2.imshow("win", image)
cv2.waitKey(0)
cv2.destroyAllWindows()