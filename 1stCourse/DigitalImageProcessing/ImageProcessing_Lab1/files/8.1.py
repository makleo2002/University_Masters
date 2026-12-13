import cv2

capImg = cv2.VideoCapture('../DorZn.avi')
while(capImg.isOpened()):
   ret, frame = capImg.read()
   if frame is None:
      break
   k = 2
   new_size = (int(frame.shape[1] * k), int(frame.shape[0] * k))
   res = cv2.resize(frame, new_size, interpolation=cv2.INTER_AREA)
   cv2.imshow("video_file",res)

   key_press = cv2.waitKey(30)
   if key_press == ord('q'):
      break

capImg.release()
cv2.destroyAllWindows()