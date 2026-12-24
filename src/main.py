import sys
from collections import Counter, deque
from pathlib import Path

import cv2
import numpy as np

SAMPLES_DIR = Path("data/samples")
MODEL_PATH = "models/yolo11n.onnx"
TRAFFIC_LIGHT_CLASS = 9      # "traffic light" in the COCO dataset
MIN_CONFIDENCE = 0.3         # ignore detections the model is less sure about
NMS_THRESHOLD = 0.45         # overlap above which two boxes count as the same light
INPUT_SIZE = 640             # the model expects 640x640 images

net = cv2.dnn.readNetFromONNX(MODEL_PATH)


def detect_traffic_lights(frame):
    h, w = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (INPUT_SIZE, INPUT_SIZE), swapRB=True)
    net.setInput(blob)
    output = net.forward()[0].T

    scores = output[:, 4 + TRAFFIC_LIGHT_CLASS]
    keep = scores > MIN_CONFIDENCE
    candidates = output[keep]
    confidences = scores[keep]

    boxes = []
    for cx, cy, bw, bh in candidates[:, :4]:
        x = (cx - bw / 2) * w / INPUT_SIZE
        y = (cy - bh / 2) * h / INPUT_SIZE
        boxes.append([int(x), int(y), int(bw * w / INPUT_SIZE), int(bh * h / INPUT_SIZE)])

    best = cv2.dnn.NMSBoxes(boxes, confidences.tolist(), MIN_CONFIDENCE, NMS_THRESHOLD)
    return [(boxes[i], float(confidences[i])) for i in np.array(best).flatten()]


# A lit lamp is bright and saturated; the dark housing and the sky are not.
LIT_LOW = (0, 50, 180)       # HSV: any hue, saturation >= 50, brightness >= 180
LIT_HIGH = (179, 255, 255)
MIN_LIT_FRACTION = 0.03      # at least 3% of the box must be lit to count
DRAW_COLORS = {"RED": (0, 0, 255), "YELLOW": (0, 255, 255), "GREEN": (0, 255, 0), "NONE": (200, 200, 200)}


def classify_color(frame, box):
    x, y, bw, bh = box
    crop = frame[max(y, 0):y + bh, max(x, 0):x + bw]
    if crop.size == 0:
        return "NONE"

    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    lit = cv2.inRange(hsv, np.array(LIT_LOW), np.array(LIT_HIGH))
    if cv2.countNonZero(lit) < MIN_LIT_FRACTION * crop.shape[0] * crop.shape[1]:
        return "NONE"

    rows, _ = np.nonzero(lit)
    position = rows.mean() / crop.shape[0]   # 0 = top of the light, 1 = bottom
    if position < 0.4:
        return "RED"
    if position < 0.62:
        return "YELLOW"
    return "GREEN"

# ---- Step 6: smoothing + decision ----
HISTORY_LENGTH = 10          # look at the last 10 frames
MIN_VOTES = 6                # a state must appear in at least 6 of them to be confirmed
MAX_FRAMES_WITHOUT_LIGHT = 75  # keep the last decision ~3 s while the light is hidden
DECISIONS = {"RED": "STOP", "YELLOW": "PREPARE TO STOP", "GREEN": "GO", "NONE": "CONTINUE"}


def main_light_state(detections):
    """The colour of the biggest (closest) classified traffic light in the frame."""
    lit = [(bw * bh, color) for (x, y, bw, bh), color in detections if color != "NONE"]
    if not lit:
        return "NONE"
    return max(lit)[1]


def confirmed_state(history, previous):
    """Change the state only when one colour wins enough recent frames."""
    state, votes = Counter(history).most_common(1)[0]
    if votes >= MIN_VOTES:
        return state
    return previous


def draw_hud(frame, state):
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (0, h - 60), (w, h), (0, 0, 0), -1)
    cv2.putText(frame, DECISIONS[state], (20, h - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, DRAW_COLORS[state], 3)
    cv2.putText(frame, f"light: {state}", (w - 220, h - 22),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)


def choose_video():
    if len(sys.argv) > 1:
        return sys.argv[1]

    videos = sorted(SAMPLES_DIR.glob("*.mp4"))
    if not videos:
        print(f"No .mp4 videos found in {SAMPLES_DIR}")
        exit()

    print("Choose a video:")
    for number, video in enumerate(videos, start=1):
        print(f"  {number}. {video.name}")

    while True:
        choice = input("Video number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(videos):
            return str(videos[int(choice) - 1])
        print(f"Please type a number between 1 and {len(videos)}")


VIDEO_PATH = choose_video()
cap = cv2.VideoCapture(VIDEO_PATH)
if not cap.isOpened():
    print(f"Could not open video: {VIDEO_PATH}")
    exit()

history = deque(maxlen=HISTORY_LENGTH)
state = "NONE"
frames_without_light = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    frame = cv2.resize(frame, (960, 540))

    detections = []
    for box, confidence in detect_traffic_lights(frame):
        color = classify_color(frame, box)
        detections.append((box, color))
        x, y, bw, bh = box
        cv2.rectangle(frame, (x, y), (x + bw, y + bh), DRAW_COLORS[color], 2)
        cv2.putText(frame, f"{color} {confidence:.2f}", (x, y - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, DRAW_COLORS[color], 1)

    frame_state = main_light_state(detections)
    if frame_state == "NONE":
        frames_without_light += 1
        if frames_without_light > MAX_FRAMES_WITHOUT_LIGHT:
            state = "NONE"
            history.clear()
    else:
        frames_without_light = 0
        history.append(frame_state)
        state = confirmed_state(history, state)
    draw_hud(frame, state)

    cv2.imshow("VISION//BOT", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
