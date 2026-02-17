import cv2

image=cv2.imread('white.png')

if image is None:
    print("Error: image could not load")
else:
    print("Image loaded successfully")

    cv2.putText(image, "Zaki", (250, 400), cv2.FONT_HERSHEY_SIMPLEX, 5, (25, 22, 0), 20)

    cv2.imshow("Text Drawing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 