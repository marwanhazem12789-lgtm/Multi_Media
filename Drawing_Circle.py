import cv2
import numpy as np

image = np.ones((500 , 500 ) , dtype=np.uint8) * 255

cv2.circle(img=image ,radius=100 , center=(250 , 250) ,thickness=2 , color=(0 , 0 , 255))

cv2.imshow("Circle in Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()