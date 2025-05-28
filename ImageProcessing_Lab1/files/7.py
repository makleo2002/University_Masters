import cv2
#cиний знак
image = cv2.imread("../DorZnak1.jpg")
hsv_img1 = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

#cv2.imshow("win1",image)


color_low1 = (100, 100, 50)
color_high1 = (140, 255, 255)
only_object1 = cv2.inRange(hsv_img1, color_low1,  color_high1)

cv2.imshow("win11",only_object1)

#желтый знак
image = cv2.imread("../DorZnak2.png")
hsv_img2 = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

#cv2.imshow("win2",image)

color_low2 = (0, 100, 100)
color_high2 = (30, 255, 255)
only_object2 = cv2.inRange(hsv_img2, color_low2,  color_high2)

cv2.imshow("win22",only_object2)

#красный
image = cv2.imread("../DorZnak3.png")
hsv_img3 = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

#cv2.imshow("win3",image)
low_color3 = (0, 100, 100)

high_color3 = (40, 255, 255)

only_object3 = cv2.inRange(hsv_img3, low_color3,  high_color3)

cv2.imshow("win33",only_object3)
cv2.waitKey(0)
cv2.destroyAllWindows()