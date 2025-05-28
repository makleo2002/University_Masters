import cv2
image = cv2.imread("../DorZnak1.jpg")

cv2.imshow("win",image)

low_color = (180,0,0)

high_color = (255, 120, 120)

only_object = cv2.inRange(image, low_color,  high_color)

cv2.imshow("win1",only_object)
cv2.waitKey(0)
cv2.destroyAllWindows()