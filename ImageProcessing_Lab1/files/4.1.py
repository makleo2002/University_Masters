import cv2
image = cv2.imread("../testfile.jpeg")
# задаем ширину изображения в пикселях

flipped1 = cv2.flip(image,0)
flipped2 = cv2.flip(image,1)
flipped3 = cv2.flip(image,-1)
cv2.imshow("win", image)
cv2.imshow("win1", flipped1)
cv2.imshow("win2", flipped2)
cv2.imshow("win3", flipped3)

cv2.waitKey(0)
cv2.destroyAllWindows()