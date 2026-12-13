import cv2
image = cv2.imread("../testfile.jpeg")
wide = 250
f = float(wide) / image.shape[1]

k=0.5
new_size = (int(wide*k), int((image.shape[0] * f)*k))
res = cv2.resize(image, new_size,  interpolation = cv2.INTER_AREA)
cv2.imshow("window_name", res)

k=2
new_size1 = (int(wide*k), int((image.shape[0] * f)*k))
res1 = cv2.resize(image, new_size1,  interpolation = cv2.INTER_AREA)
cv2.imshow("window_name1", res1)
cv2.waitKey(0)
cv2.destroyAllWindows()