import cv2
import numpy as np

img = np.ones((400, 400), dtype=np.uint8) * 255

cv2.rectangle(img, (100, 100), (300, 300), 0, thickness=2)

cv2.line(img, (100, 100), (300, 300), 0, thickness=2)

cv2.line(img, (300, 100), (100, 300), 0, thickness=2)

cv2.imshow("Letter X", img)

cv2.waitKey(0)
cv2.destroyAllWindows()