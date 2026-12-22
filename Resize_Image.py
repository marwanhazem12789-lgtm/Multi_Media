import cv2
import imutils
image = cv2.imread("image.png")

translated = imutils.resize(image=image , height= 50 ,width= 50)
cv2.imshow("Original Image", image)
cv2.imshow("Rizes Image", translated)
cv2.waitKey(0)
cv2.destroyAllWindows()