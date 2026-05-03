import cv2
import numpy as np

# Load image
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Sobel along Y-axis
sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

# Convert to absolute values and uint8
sobely = np.absolute(sobely)
sobely = np.uint8(sobely)

# Show results
cv2.imshow("Original", image)
cv2.imshow("Sobel Y Edge", sobely)

cv2.waitKey(0)
cv2.destroyAllWindows()
