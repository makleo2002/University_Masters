import cv2
image = cv2.imread("../testfile.jpeg")

(h, w) = image.shape[:2]
center = (w / 2, h / 2)

prepObj = cv2.getRotationMatrix2D(center, 180, 1.0)

rotated = cv2.warpAffine(image, prepObj, (w, h))

k=0.5
new_size = (int(rotated.shape[1]*k), int(rotated.shape[0]*k))
res = cv2.resize(rotated, new_size,  interpolation = cv2.INTER_AREA)

cv2.imshow("win",image)
cv2.imshow("win1", res)
cv2.waitKey(0)
cv2.destroyAllWindows()