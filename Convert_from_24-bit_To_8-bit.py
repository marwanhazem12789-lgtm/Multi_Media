import cv2

bgr_image = cv2.imread('image.png')

gray_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)

cv2.imshow("BGR Image - 24 bit", bgr_image)
cv2.imshow("Gray Image - 8 bit", gray_image)

cv2.waitKey(0)
cv2.destroyAllWindows()