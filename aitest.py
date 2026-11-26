from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO("best.pt")  # <-- Replace with your actual model path if needed

# Start the webcam (USB camera at index 1)
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

# Optional: Set resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Confirm camera opened
if not cap.isOpened():
    print("❌ Could not open camera.")
    exit()

print("✅ Camera opened successfully. Press 'q' to quit.")

while True:
    ret, frame = cap.read()

    # Exit if frame not received
    if not ret or frame is None:
        print("⚠️ No frame received. Exiting loop.")
        break

    # Run inference
    results = model(frame)

    # Draw results
    annotated_frame = results[0].plot()

    # Show frame
    cv2.imshow("YOLOv8 Detection", annotated_frame)

    # Quit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
