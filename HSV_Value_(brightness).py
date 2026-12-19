import cv2
import numpy as np

image = cv2.imread('image.png ',  cv2.IMREAD_COLOR_BGR)

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

value_Channel = hsv_image[:, :, 2]

value_Channel = np.clip(value_Channel + 5, a_min=0, a_max=255)

hsv_image[:, :, 2] = value_Channel


modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

cv2.imshow('Original Image', image)
cv2.imshow('Modified Value Image', modified_image)
cv2.waitKey(0)
cv2.destroyAllWindows()