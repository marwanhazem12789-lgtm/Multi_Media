import cv2
import numpy as np

img = np.ones((300, 300 , 3), dtype=np.uint8) * 255

cv2.rectangle(img, (100, 100), (200, 200), (0 , 255 , 0))

scaled_img = cv2.resize(
    img,
    dsize=None,
    fx=1.5,
    fy=1.5,
)

cv2.imshow("Original Image", img)
cv2.imshow("Scaled Image", scaled_img)

cv2.waitKey(0)
cv2.destroyAllWindows()