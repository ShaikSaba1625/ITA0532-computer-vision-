import cv2

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Scale to bigger size (2x)
bigger = cv2.resize(image, None, fx=2, fy=2)

# Scale to smaller size (0.5x)
smaller = cv2.resize(image, None, fx=0.5, fy=0.5)

# Show images
cv2.imshow("Original", image)
cv2.imshow("Bigger Image", bigger)
cv2.imshow("Smaller Image", smaller)

cv2.waitKey(0)
cv2.destroyAllWindows()
