import cv2
import numpy as np

# Load image
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Sobel X and Y
sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

# Combine X and Y edges
sobelxy = cv2.magnitude(sobelx, sobely)

# Convert to uint8
sobelxy = np.uint8(np.absolute(sobelxy))

# Show results
cv2.imshow("Original", image)
cv2.imshow("Sobel XY Edge", sobelxy)

cv2.waitKey(0)
cv2.destroyAllWindows()
