import cv2

camera = cv2.VideoCapture(0)

frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec=cv2.VideoWriter_fourcc(*'XVID')
recorder=cv2.VideoWriter('recorded_video.mp4', codec, 20.0, (frame_width, frame_height))

while True:
    success,Image=camera.read()

    if not success:
        break

    recorder.write(Image)
    cv2.imshow("Recording Video", Image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
recorder.release()
cv2.destroyAllWindows()