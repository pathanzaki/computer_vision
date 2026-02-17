import cv2

image=cv2.imread('white.png')

if image is None:
    print("Error: image could not load")
else:
    print("Image loaded successfully")

    pt1 = (10, 100)  # Starting point of the line
    pt2= (600, 100)  # Ending point of the line
    color=(255, 22, 0)  # Line color (BGR format)
    thickness=100

    cv2.line(image, pt1, pt2, color, thickness)

    cv2.imshow("Line Drawing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()