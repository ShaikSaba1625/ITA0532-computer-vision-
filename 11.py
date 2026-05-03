import cv2
import numpy as np

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Get image size
rows, cols = image.shape[:2]

# Select 3 points from the original image
pts1 = np.float32([[50, 50], [200, 50], [50, 200]])

# Select corresponding points for transformed image
pts2 = np.float32([[10, 100], [200, 50], [100, 250]])

# Get affine transformation matrix
M = cv2.getAffineTransform(pts1, pts2)

# Apply affine transformation
affine = cv2.warpAffine(image, M, (cols, rows))

# Show images
cv2.imshow("Original", image)
cv2.imshow("Affine Transformation", affine)

cv2.waitKey(0)
cv2.destroyAllWindows()
