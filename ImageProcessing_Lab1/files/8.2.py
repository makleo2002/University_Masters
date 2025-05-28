import cv2

capImg = cv2.VideoCapture('../DorZn.avi')
while(capImg.isOpened()):
   ret, frame = capImg.read()
   if frame is None:
      break
   flipped = cv2.flip(frame,1)
   cv2.imshow("video_file",flipped)

   key_press = cv2.waitKey(30)
   if key_press == ord('q'):
      break

capImg.release()
cv2.destroyAllWindows()