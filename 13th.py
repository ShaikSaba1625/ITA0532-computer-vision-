import cv2
import numpy as np

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Get image size
rows, cols = image.shape[:2]

# Define 4 points in the original image
pts_src = np.float32([[50, 50], [300, 50], [50, 300], [300, 300]])

# Define corresponding 4 points in destination image
pts_dst = np.float32([[10, 100], [300, 50], [100, 300], [280, 280]])

# Compute Homography matrix
H, status = cv2.findHomography(pts_src, pts_dst)

# Apply transformation using Homography
transformed = cv2.warpPerspective(image, H, (cols, rows))

# Show images
cv2.imshow("Original", image)
cv2.imshow("Homography Transformation", transformed)

cv2.waitKey(0)
cv2.destroyAllWindows()
