import cv2

img = cv2.imread('image.png ',  cv2.IMREAD_COLOR_BGR)


hsv_image = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

hue_channel = hsv_image[:, :, 0]
hue_channel = (hue_channel + 5) % 180
hsv_image[:, :, 0] = hue_channel

# Convert back to BGR
modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

# Display the images
cv2.imshow('Original Image', img)
cv2.imshow('Modified Hue Image', modified_image)
cv2.waitKey(0)
cv2.destroyAllWindows()