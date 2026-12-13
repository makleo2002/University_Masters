import cv2
#cиний знак
image = cv2.imread("../DorZnak1.jpg")

#cv2.imshow("win1",image)
low_color1 = (180,0,0)

high_color1 = (255, 120, 120)

only_object1 = cv2.inRange(image, low_color1,  high_color1)

cv2.imshow("win11",only_object1)

#cиний знак
image = cv2.imread("../DorZnak2.png")

#cv2.imshow("win2",image)
low_color2 = (0, 100, 100)

high_color2 = (100, 255, 255)

only_object2 = cv2.inRange(image, low_color2,  high_color2)

cv2.imshow("win22",only_object2)

#cиний знак
image = cv2.imread("../DorZnak3.png")

#cv2.imshow("win3",image)
low_color3 = (0,0,100)

high_color3 = (100, 100, 255)

only_object3 = cv2.inRange(image, low_color3,  high_color3)

cv2.imshow("win33",only_object3)
cv2.waitKey(0)
cv2.destroyAllWindows()