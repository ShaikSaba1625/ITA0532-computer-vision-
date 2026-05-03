import cv2

# Load image
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Rotate clockwise (90 degrees)
clockwise = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

# Rotate counterclockwise (90 degrees)
counter_clockwise = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Show images
cv2.imshow("Original", image)
cv2.imshow("Clockwise", clockwise)
cv2.imshow("Counter Clockwise", counter_clockwise)

cv2.waitKey(0)
cv2.destroyAllWindows()
