import cv2

image=cv2.imread('white.png')

if image is None:
    print("Error: image could not load")
else:
    print("Image loaded successfully")

    cv2.circle(image, (400, 400), 250, (25, 22, 0), -1)

    cv2.imshow("Circle Drawing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()