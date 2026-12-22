import cv2
import imutils as im
image = cv2.imread("images.png" , cv2.IMREAD_GRAYSCALE)
after = im.rotate(image=image , angle=15)

cv2.imshow("Original Image" , image)
cv2.imshow("After Procces" , after)

cv2.waitKey()
cv2.destroyAllWindows()
