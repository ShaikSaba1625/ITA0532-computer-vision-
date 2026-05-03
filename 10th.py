import cv2
import numpy as np

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Get image dimensions
rows, cols = image.shape[:2]

# Define translation (shift)
tx = 100   # move right (use negative to move left)
ty = 50    # move down (use negative to move up)

# Translation matrix
M = np.float32([[1, 0, tx],
                [0, 1, ty]])

# Apply translation
moved = cv2.warpAffine(image, M, (cols, rows))

# Show images
cv2.imshow("Original", image)
cv2.imshow("Moved Image", moved)

cv2.waitKey(0)
cv2.destroyAllWindows()
