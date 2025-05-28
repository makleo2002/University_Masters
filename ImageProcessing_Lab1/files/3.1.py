import cv2
image = cv2.imread("../testfile.jpeg")

(h, w) = image.shape[:2]
center = (w / 2, h / 2)

prepObj1 = cv2.getRotationMatrix2D(center, 45, 1.0)
# повернем исходное изображение на 45°,
# результат запишем в переменную rotated
rotated1 = cv2.warpAffine(image, prepObj1, (w, h))

prepObj2 = cv2.getRotationMatrix2D(center, 90, 1.0)
# повернем исходное изображение на 90°,
# результат запишем в переменную rotated
rotated2 = cv2.warpAffine(image, prepObj2, (w, h))

prepObj3 = cv2.getRotationMatrix2D(center, 120, 1.0)
# повернем исходное изображение на 180°,
# результат запишем в переменную rotated
rotated3 = cv2.warpAffine(image, prepObj3, (w, h))
# выводим исходное изображение на экран
cv2.imshow("win",image)
# выводим повернутое изображение на экран
cv2.imshow("win1", rotated1)
cv2.imshow("win2", rotated2)
cv2.imshow("win3", rotated3)

cv2.waitKey(0)
cv2.destroyAllWindows()