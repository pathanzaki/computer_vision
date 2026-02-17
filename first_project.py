import cv2

def record_video():
    print("Video recording started... Press 'q' to stop")

    camera = cv2.VideoCapture(0)

    frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

    codec = cv2.VideoWriter_fourcc(*'XVID')
    recorder = cv2.VideoWriter('recorded_video.mp4', codec, 20.0, (frame_width, frame_height))

    while True:
        success, frame = camera.read()
        if not success:
            break

        recorder.write(frame)
        cv2.imshow("Recording Video", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    recorder.release()
    cv2.destroyAllWindows()
    print("Video saved as recorded_video.mp4")


def live_camera():
    print("Live camera started... Press 'q' to exit")

    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Live Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


def image_operations():
    path = input("Enter image path: ")
    image = cv2.imread(path)

    if image is None:
        print("Image not found")
        return

    print("""
1. Resize Image
2. Rotate Image
3. Flip Image
4. Crop Image
""")

    ch = input("Choose option: ")

    if ch == "1":
        resized = cv2.resize(image, (300,300))
        cv2.imshow("Resized", resized)
        cv2.imwrite("resized_output.png", resized)

    elif ch == "2":
        (h,w) = image.shape[:2]
        center = (w//2, h//2)
        M = cv2.getRotationMatrix2D(center, 45, 1.0)
        rotated = cv2.warpAffine(image, M, (w,h))
        cv2.imshow("Rotated", rotated)

    elif ch == "3":
        flipped = cv2.flip(image, 1)
        cv2.imshow("Flipped", flipped)

    elif ch == "4":
        crop = image[100:300, 100:300]
        cv2.imshow("Cropped", crop)

    else:
        print("Invalid Choice")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ---------------- MAIN PROGRAM ---------------- #

while True:
    print("""
===== USER CAMERA PROJECT =====
1. Record Video
2. Live Camera
3. Image Operations
4. Exit
""")

    choice = input("Enter your choice: ")

    if choice == "1":
        record_video()

    elif choice == "2":
        live_camera()

    elif choice == "3":
        image_operations()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid choice")
