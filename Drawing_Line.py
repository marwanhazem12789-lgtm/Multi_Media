import cv2
import numpy as np

image = np.ones((500 , 500 ) , dtype=np.uint8) * 255

cv2.line(img=image , pt1=(250 , 150) , pt2=(300 , 400) , thickness=2 , color=(0 , 0 , 255))

cv2.imshow("Line in Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()