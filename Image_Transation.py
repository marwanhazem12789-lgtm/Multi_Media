import cv2
import imutils
image = cv2.imread("images.png" , cv2.IMREAD_GRAYSCALE)
translated =imutils.translate(image=image , x=30 , y=30)
cv2.imshow("Original Image", image)
cv2.imshow("Moved Image", translated)
cv2.waitKey(0)
cv2.destroyAllWindows()