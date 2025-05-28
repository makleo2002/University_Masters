import cv2
image = cv2.imread("../testfile.jpeg")

crop = image[500:800, 850:1250]
flipped_image = cv2.flip(crop,1)
# запишем изображение на диск в формате .png

cv2.imshow("win",image)
cv2.imshow("win1",flipped_image)
cv2.imwrite("flipped.png", flipped_image)
cv2.waitKey(0)
cv2.destroyAllWindows()