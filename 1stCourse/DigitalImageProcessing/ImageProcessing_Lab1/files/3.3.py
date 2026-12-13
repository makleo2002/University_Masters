import cv2
image = cv2.imread("../testfile.jpeg")

crop = image[500:800, 850:1250]


(h, w) = crop.shape[:2]
center = (w / 2, h / 2)

prepObj = cv2.getRotationMatrix2D(center, 180, 1.0)

rotated = cv2.warpAffine(crop, prepObj, (w, h))

cv2.imshow("win",image)
cv2.imshow("win1", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()