import numpy as np
# подключение библиотеки opencv
import cv2

fileName = '../paint.png'
image = cv2.imread(fileName)
hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

hsv_min_blue = np.array((105, 150, 0), np.uint8)
hsv_max_blue = np.array((135, 255, 210), np.uint8)

hsv_msk1 = cv2.inRange( hsv_img, hsv_min_blue, hsv_max_blue)
contours1, hierarchy1 = cv2.findContours(hsv_msk1, cv2.RETR_LIST,  cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours( image, contours1, -1, (0,0,0),  3, cv2.LINE_AA, hierarchy1, 2)

hsv_min_red = np.array((130, 100, 100), np.uint8)
hsv_max_red = np.array((180, 255, 255), np.uint8)

hsv_msk2 = cv2.inRange(hsv_img, hsv_min_red, hsv_max_red)
contours2, hierarchy2 = cv2.findContours(hsv_msk2, cv2.RETR_LIST,  cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(image, contours2, -1, (0,0,0),  3, cv2.LINE_AA, hierarchy2, 2)


hsv_min_yellow = np.array((0, 100, 100), np.uint8)
hsv_max_yellow = np.array((30, 255, 255), np.uint8)

hsv_msk3 = cv2.inRange( hsv_img, hsv_min_yellow, hsv_max_yellow)
contours3, hierarchy3 = cv2.findContours(hsv_msk3, cv2.RETR_LIST,  cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours( image, contours3, -1, (0,0,0),  3, cv2.LINE_AA, hierarchy3, 2)

cv2.imshow("contours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()