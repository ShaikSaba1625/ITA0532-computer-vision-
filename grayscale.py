import cv2

# Read the image
image = cv2.imread(r'C:\Users\shaik\Downloads\butterfly.jpg')

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Show images
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray_image)

# Wait until key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()
