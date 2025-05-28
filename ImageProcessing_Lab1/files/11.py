import numpy as np
import cv2
import time

capImg = cv2.VideoCapture('../DorZn.avi')

while(capImg.isOpened()):

 ret, frame = capImg.read()

 if frame is None:
    break
 frame_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
 crop_frame = frame[160:270, 150:650]
 crop_frame_hsv = frame_hsv[160:270, 150:650]

# фильтр для синего цвета
 low_Blue = np.array([105, 150, 0],  dtype = "uint8")
 high_Blue = np.array([135, 255, 255],  dtype = "uint8")
# фильтр для желтого цвета
 low_Yel = np.array([20, 100, 100], dtype = "uint8")
 high_Yel = np.array([40, 255, 255],  dtype = "uint8")
# фильтр для красного цвета
# красный в сторону оранжевой области
 low_Red_O = np.array([0, 100, 110],  dtype = "uint8")
 high_Red_O = np.array([10, 165, 155],  dtype = "uint8")
# красный в сторону фиолетовой области
 low_Red_V = np.array([160, 55, 40],  dtype = "uint8")
 high_Red_V = np.array([180, 105, 120],  dtype = "uint8")

 blue_mask = cv2.inRange(crop_frame_hsv, low_Blue,  high_Blue)
 yel_mask = cv2.inRange(crop_frame_hsv, low_Yel,  high_Yel)
 red1_mask = cv2.inRange(crop_frame_hsv,  low_Red_O, high_Red_O)
 red2_mask = cv2.inRange(crop_frame_hsv,  low_Red_V, high_Red_V)

 full_mask = red1_mask + red2_mask + blue_mask +  yel_mask

 contours, hierarchy = cv2.findContours (full_mask.copy(),  cv2.RETR_TREE,  cv2.CHAIN_APPROX_SIMPLE)
 for icontour in contours:
   rect = cv2.minAreaRect(icontour)
   area = int(rect[1][0]*rect[1][1])

   if area > 100:
     box = cv2.boxPoints(rect)
     box = np.int32(box)
     cv2.drawContours(crop_frame,[box],0, (0,255,255),2)

 cv2.imshow("win1", full_mask)
 cv2.imshow("win2", frame)
 cv2.imshow("win3", crop_frame)
 time.sleep(0.05)
 key_press = cv2.waitKey(30)

 if key_press == ord('q'):
    break
capImg.release()
