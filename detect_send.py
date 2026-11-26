# import cv2
# from ultralytics import YOLO
# import serial
# import time

# # Load your trained model
# model = YOLO("best.pt")

# # Connect to ESP32 (check your COM port and update baud rate if needed)
# esp32 = serial.Serial('COM3', 115200)
# time.sleep(2)  # Wait for connection to establish

# # Define your object prices here
# object_prices = {
#     "banana": 10,
#     "carrot": 5,
#     "orange": 7,
#     "red cup": 12,
#     "toiletpapier": 15
# }

# # Open camera
# cap = cv2.VideoCapture(0)

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model(frame)[0]

#     for result in results.boxes.data.tolist():
#         x1, y1, x2, y2, conf, cls = result
#         label = model.names[int(cls)]

#         # Only send valid objects from your dataset
#         if label in object_prices:
#             esp32.write((label + "\n").encode())
#             print(f"Sent to ESP32: {label}")
#             time.sleep(1)

#     # Show frame
#     cv2.imshow("Smart Cart Camera", frame)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()




import cv2
from ultralytics import YOLO
import serial
import time

# Load your trained model
model = YOLO("best.pt")

# Connect to ESP32
esp32 = serial.Serial('COM3', 115200)
time.sleep(2)

# Define your object prices
object_prices = {
    "banana": 10,
    "carrot": 5,
    "orange": 7,
    "red cup": 12,
    "toiletpapier": 15
}

# Open camera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)[0]

    for result in results.boxes.data.tolist():
        x1, y1, x2, y2, conf, cls = result
        label = model.names[int(cls)]

        if label in object_prices:
            esp32.write((label + "\n").encode())
            print(f"Sent to ESP32: {label}")
            time.sleep(1)

    # Show the camera feed
    cv2.imshow("Smart Cart Camera", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        esp32.write(b"CLEAR\n")
        print("Session cleared.")

cap.release()
cv2.destroyAllWindows()
