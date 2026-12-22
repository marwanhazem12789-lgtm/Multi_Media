import cv2

image = cv2.imread("image.png" , cv2.IMREAD_GRAYSCALE)
after = cv2.convertScaleAbs(image , alpha=5 , beta=5)

cv2.imshow("Original Image" , image)
cv2.imshow("After Procces" , after)

cv2.waitKey()
cv2.destroyAllWindows()
