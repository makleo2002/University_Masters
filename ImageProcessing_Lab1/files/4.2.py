import cv2
image = cv2.imread("../testfile.jpeg")
# задаем ширину изображения в пикселях

# вычисляем коэффициент, чтобы сохранить соотношение
# сторон
crop = image[500:800, 850:1250]


flipped = cv2.flip(crop,1)

cv2.imshow("win",image)
cv2.imshow("win1",flipped)
cv2.waitKey(0)
cv2.destroyAllWindows()