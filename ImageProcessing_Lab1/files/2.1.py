import cv2
image = cv2.imread("../testfile.jpeg")

# вырежем фрагмент изображения, используя срезы y1:y2, x1:x2
crop = image[500:800, 850:1250]
# ???
cv2.imshow("win",image)
# выводим фрагмент изображения crop в окне CropImage
cv2.imshow("win1",crop)
cv2.waitKey(0)
cv2.destroyAllWindows()