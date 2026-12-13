import numpy as np
# подключение библиотеки opencv
import cv2

capImg = cv2.VideoCapture('../DorZn.avi')

while(capImg.isOpened()):

 ret, frame = capImg.read()
 if frame is None:
    break
 frame_hsv = cv2.cvtColor(frame,
 cv2.COLOR_BGR2HSV)
 crop_frame = frame[60:270, 30:750]
 crop_frame_hsv = frame_hsv[60:270, 30:750]

 low_Red = np.array([150, 100, 100],
 dtype = "uint8")
 high_Red = np.array([180, 255, 255],
 dtype = "uint8")

 red_mask = cv2.inRange(crop_frame_hsv, low_Red,
 high_Red)

 cv2.imshow("win", red_mask)
# в окне video_frame вырезку из кадра
 cv2.imshow("win1", crop_frame)

 key_press = cv2.waitKey(30)

 if key_press == ord('q'):
    break

capImg.release()
cv2.destroyAllWindows()
