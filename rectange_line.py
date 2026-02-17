import cv2

image=cv2.imread('white.png')

if image is None:
    print("Error: image could not load")
else:
    print("Image loaded successfully")

    pt1 = (500, 500)
    pt2 = (50,250)

    color=(255, 22, 0)  # Line color (BGR format)
    thickness=50

    cv2.rectangle(image, pt1, pt2, color, thickness)

    cv2.imshow("Rectangle Drawing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()