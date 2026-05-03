import cv2
import numpy as np

image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

pts_src = np.array([[50, 50], [300, 50], [300, 300], [50, 300]], dtype=np.float32)
pts_dst = np.array([[10, 100], [300, 50], [280, 300], [50, 280]], dtype=np.float32)

H, _ = cv2.findHomography(pts_src, pts_dst)

output = cv2.warpPerspective(image, H, (400, 400))

cv2.imshow("Original", image)
cv2.imshow("Transformed", output)

cv2.waitKey(0)
cv2.destroyAllWindows()
