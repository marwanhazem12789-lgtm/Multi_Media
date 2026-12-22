import cv2
import numpy as np

image = np.ones((500 , 500) , dtype=np.uint8) * 255
cv2.line(img=image , pt1=(350 , 100) , pt2=(250 , 400) , color=(1) ,thickness=2 )

cv2.imshow("Line in Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()