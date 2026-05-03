import cv2
import numpy as np

# Load image
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Sobel along X-axis
sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)

# Convert to absolute values and uint8
sobelx = np.absolute(sobelx)
sobelx = np.uint8(sobelx)

# Show results
cv2.imshow("Original", image)
cv2.imshow("Sobel X Edge", sobelx)

cv2.waitKey(0)
cv2.destroyAllWindows()
