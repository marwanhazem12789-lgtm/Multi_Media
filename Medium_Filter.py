import cv2 

image = cv2.imread("images.png" , cv2.IMREAD_GRAYSCALE)

after = cv2.medianBlur(image,ksize=11)

cv2.imshow("Original Image" , image)
cv2.imshow("After Procces" , after)

cv2.waitKey()
cv2.destroyAllWindows()
