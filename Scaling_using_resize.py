import cv2
import numpy as np

img = np.ones((300, 300 , 3), dtype=np.uint8) * 255

cv2.rectangle(img=img , pt1=(270 , 100) , pt2=(75 , 275) , color=(1) , thickness=2)

after  = cv2.resize(img,fx = 0.5 , fy=0.5 ,dsize=None )
cv2.imshow("Original Image", img)
cv2.imshow("after Image", after)

cv2.waitKey(0)
cv2.destroyAllWindows()