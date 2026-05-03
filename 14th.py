import cv2
import numpy as np

# Load image (paste your path here)
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Get image size
rows, cols = image.shape[:2]

# Source points (from original image)
src_pts = np.float32([[50, 50], [300, 50], [50, 300], [300, 300]])

# Destination points (where you want them mapped)
dst_pts = np.float32([[0, 0], [cols, 0], [0, rows], [cols, rows]])

# Find Homography matrix
H, _ = cv2.findHomography(src_pts, dst_pts)

# Apply Homography transformation
result = cv2.warpPerspective(image, H, (cols, rows))

# Show images
cv2.imshow("Original Image", image)
cv2.imshow("Homography Result", result)

cv2.waitKey(0)
cv2.destroyAllWindows()
