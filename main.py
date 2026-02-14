import time
import cv2
from ultralytics import YOLO

# Load YOLOv8 nano model (auto-downloads on first run, ~6MB)
model = YOLO("yolov8n.pt")

# Get COCO class names from the model
CLASS_NAMES = model.names  # {0: 'person', 1: 'bicycle', ...}

# Prompt user
user_input = input("What are you looking for? ").strip().lower()

# Check if the object is in YOLO's vocabulary
matching_ids = [id for id, name in CLASS_NAMES.items() if name == user_input]
if not matching_ids:
    print(f"\nWarning: '{user_input}' is not in the detectable objects list.")
    print("Available objects:")
    print(", ".join(sorted(CLASS_NAMES.values())))
    print()
    proceed = input("Continue anyway? (y/n): ").strip().lower()
    if proceed != "y":
        exit()

print(f"Okay, I will look for '{user_input}'. Press 'q' to quit.\n")

# Open Mac camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

last_alert_time = 0
ALERT_COOLDOWN = 5  # seconds between console alerts
CONFIDENCE_THRESHOLD = 0.5 # only alerts when above threshold

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Run YOLOv8 detection
    results = model(frame, verbose=False)

    # results is a list with one entry per image we passed in (just one frame here).
    # Each result contains .boxes — every object YOLO detected in that frame,
    # with its class, confidence score, and bounding box coordinates.
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            class_name = CLASS_NAMES[class_id]
            confidence = float(box.conf[0])

            if class_name == user_input and confidence > CONFIDENCE_THRESHOLD:
                # Print alert (throttled to once every 5 seconds)
                if time.time() - last_alert_time >= ALERT_COOLDOWN:
                    print(f"[ALERT] Detected: {class_name} (confidence: {confidence:.2f})")
                    last_alert_time = time.time()

                # Draw bounding box (every frame, regardless of cooldown)
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                label = f"{class_name} {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    # Show the frame
    cv2.imshow("SpotIt", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
