import cv2
image = cv2.imread("../testfile.jpeg")
# задаем ширину изображения в пикселях

# вычисляем коэффициент, чтобы сохранить соотношение
# сторон
crop = image[500:800, 850:1250]

k=3
new_size = (int(crop.shape[1]*k), int(crop.shape[0]*k))
res = cv2.resize(crop, new_size,  interpolation = cv2.INTER_AREA)
cv2.imshow("window_name1", res)
cv2.waitKey(0)
cv2.destroyAllWindows()