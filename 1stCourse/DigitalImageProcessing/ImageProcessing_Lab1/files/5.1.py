import cv2
image = cv2.imread("../testfile.jpeg")

crop = image[500:800, 850:1250]

cv2.imshow("win",image)
cv2.imshow("win1", crop)
cv2.imwrite("crop.jpg", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()