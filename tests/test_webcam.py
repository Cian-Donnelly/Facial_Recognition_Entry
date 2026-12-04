import cv2

# Open webcam on laptop
camera = cv2.VideoCapture(0)

# Check whether the webcam has opened
if not camera.isOpened():
    print("The Webcam Could NOT Be Opened!")
    exit()

print("The Webcam Has Began!")
print("Press q To Close The Camera")

# Continously capture video
while True:
    success, frame = camera.read()

    if not success:
        print("Failed To Capture Image!")
        break

    # Display the Webcam Video
    cv2.imshow("Community Centre Access Control", frame)

    # Press q to Exit
    if cv2.waitKey(1) == ord("q"):
        break

# Release Webcam Sources
camera.release()

# Close The Webcam
cv2.destroyAllWindows()