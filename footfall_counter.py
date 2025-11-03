from ultralytics import YOLO
import cv2
import numpy as np

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Load your video
video_path = "6387-191695740.mp4"
cap = cv2.VideoCapture(video_path)

# Check video width and height for saving
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Output video writer
out = cv2.VideoWriter('output.avi', cv2.VideoWriter_fourcc(*'XVID'), fps, (width, height))

# Define counting line position
line_y = 300
offset = 50

# Counters
entry_count = 0
exit_count = 0
previous_centers = []

while cap.isOpened():
    ret, frame = cap.read()
    if not ret or frame is None:
        print("Video ended or frame not available.")
        break

    # Run YOLO detection
    results = model(frame)
    boxes = results[0].boxes.xyxy.cpu().numpy()
    classes = results[0].boxes.cls.cpu().numpy()
    centers = []

    # Draw detections
    for i, box in enumerate(boxes):
        if int(classes[i]) == 0:  # person class
            x1, y1, x2, y2 = map(int, box)
            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2
            centers.append((cx, cy))
            cv2.circle(frame, (cx, cy), 4, (0, 255, 0), -1)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

    # Compare with previous frame centers to detect crossing
    for (cx, cy) in centers:
        closest_prev = None
        min_dist = float("inf")
        for (px, py) in previous_centers:
            dist = np.hypot(cx - px, cy - py)
            if dist < min_dist:
                min_dist = dist
                closest_prev = (px, py)

        if closest_prev and min_dist < 40:
            px, py = closest_prev
            if py < line_y and cy >= line_y:
                entry_count += 1
            elif py > line_y and cy <= line_y:
                exit_count += 1

    previous_centers = centers

    # Draw line and text
    cv2.line(frame, (0, line_y), (frame.shape[1], line_y), (0, 0, 255), 2)
    cv2.putText(frame, f"Entries: {entry_count}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Exits: {exit_count}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    # Write frame to output video
    out.write(frame)

    # Display window
    cv2.imshow("Footfall Counter", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print(f"✅ Final Entry Count: {entry_count}")
print(f"✅ Final Exit Count: {exit_count}")
print("🎥 Output video saved as 'output.avi'")
