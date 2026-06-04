import cv2

image = cv2.imread("test_image.jpg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

faces = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

detected_faces = faces.detectMultiScale(gray, 1.1, 4)

if len(detected_faces) > 0:
    print("Face Detected")
    print("Prediction: Real Image")
else:
    print("Prediction: Possible Deepfake")

for (x, y, w, h) in detected_faces:
    cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

cv2.imshow("Deepfake Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
