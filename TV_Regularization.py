import cv2
from skimage.restoration import denoise_tv_chambolle

image = cv2.imread("images.png")
smothess = denoise_tv_chambolle(image=image , weight=0.9)

cv2.imshow("Original Image", image)
cv2.imshow("smoth Image", smothess)
cv2.waitKey(0)
cv2.destroyAllWindows()