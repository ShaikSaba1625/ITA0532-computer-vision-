import cv2
import numpy as np

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Get image size
rows, cols = image.shape[:2]

# Select 4 points from original image
pts1 = np.float32([[50, 50], [300, 50], [50, 300], [300, 300]])

# Select corresponding points for perspective transform
pts2 = np.float32([[0, 0], [cols, 0], [0, rows], [cols, rows]])

# Get perspective transformation matrix
M = cv2.getPerspectiveTransform(pts1, pts2)

# Apply perspective transformation
perspective = cv2.warpPerspective(image, M, (cols, rows))

# Show images
cv2.imshow("Original", image)
cv2.imshow("Perspective Transformation", perspective)

cv2.waitKey(0)
cv2.destroyAllWindows()
