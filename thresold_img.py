import cv2

img = cv2.imread('zaki_img.png')

ret, thresh_img= cv2.threshold(img, 127, 215, cv2.THRESH_BINARY)

cv2.imshow("Original Image", img)
cv2.imshow("Threshold Image", thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()