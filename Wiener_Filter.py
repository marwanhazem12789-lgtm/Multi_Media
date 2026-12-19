import cv2
from scipy.signal import wiener

img = cv2.imread('image.png ',  cv2.IMREAD_GRAYSCALE)
res = wiener(img.astype(float), mysize=(5, 5)).astype('uint8')

cv2.imshow('Original', img)
cv2.imshow('Wiener Result', res)
cv2.waitKey(0)
cv2.destroyAllWindows()