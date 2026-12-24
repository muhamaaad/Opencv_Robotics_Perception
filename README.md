<h1 align="center">🚦 VISION//BOT</h1>
<p align="center"><strong>SEE THE LIGHT. UNDERSTAND IT. DECIDE.</strong></p>

<p align="center">
<img src="https://img.shields.io/badge/TOPIC-PERCEPTION-0B1220?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/COMPUTER_VISION-OPENCV-38BDF8?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/ROBOTICS-ROS_2-8B5CF6?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/STATUS-IN_DEVELOPMENT-22C55E?style=for-the-badge&labelColor=0B1220" />
</p>

<p align="center">
  <strong>Intelligent Traffic Light Detection and Decision-Making System for Autonomous Vehicles</strong>
  <br />
  Detects traffic lights in camera images, classifies their color, and decides whether the vehicle should stop, prepare to stop, or go.
</p>

<p align="center">
<a href="#course-context">Course Context</a> •
<a href="#overview">Overview</a> •
<a href="#features">Features</a> •
<a href="#architecture">Architecture</a> •
<a href="#how-detection-works">Detection</a> •
<a href="#decision-logic">Decision</a> •
<a href="#demo">Demo</a> •
<a href="#installation">Installation</a> •
<a href="#team">Team</a>
</p>

---

<a id="course-context"></a>
## ◈ 00 — COURSE CONTEXT

This project was developed as the final project for the course **Software Development for Intelligent Autonomous Vehicles (67006)**, taught by **Yuri Yurchenko**, under the **Perception** topic.

| Topic | Description |
| :--- | :--- |
| **Course** | Software Development for Intelligent Autonomous Vehicles (67006) |
| **Lecturer** | Yuri Yurchenko |
| **Chosen topic** | Perception |
| **Environment** | Local machine (Windows PowerShell / Linux Bash terminal) |
| **Course concepts applied** | ROS 2 image topics, `cv_bridge`, OpenCV color spaces and image processing |
| **Provided by the course** | None (built and run locally) |
| **Built by us** | Traffic light detection, color classification, temporal smoothing, decision logic, HUD, testing |

> The focus of this project is **perception and decision-making**: understanding what the traffic light shows and choosing the correct reaction. Vehicle control is used only to demonstrate the decision.

---

<a id="overview"></a>
## ◈ 01 — OVERVIEW

**VISION//BOT** is a computer vision system that gives an autonomous vehicle the ability to recognize traffic lights and react to them according to traffic rules.

The system receives images or video from a camera (a recorded driving clip, a dataset, or a simulated camera in ROS 2). A perception module finds traffic lights in each frame and classifies their color. A decision module turns that color into an action, and the result is displayed on screen.

> **The mission is simple:** turn raw camera images into a driving decision.

### The Pipeline

| INPUT | PROCESSING | DECISION | OUTPUT |
| :--- | :--- | :--- | :--- |
| 📷 **Camera / Video** | 👁️ **Detection** | 🧠 **Decision Logic** | 🖥️ **Display** |
| Images, driving clips, ROS 2 image topic | Locate traffic lights, classify red / yellow / green | Stop / prepare to stop / go | Bounding box, color label, decision on screen |

### Example Output

| Detected light | Decision |
| :---: | :--- |
| 🔴  **RED** | **STOP** before the stop line |
| 🟡  **YELLOW** | **PREPARE TO STOP** |
| 🟢  **GREEN** | **GO** with caution |
| ⚪  **NONE** | Continue, keep scanning |

---

<a id="features"></a>
## ◈ 02 — FEATURES

<table>
  <tr>
    <td width="50%">
      <strong>🚦 Traffic Light Detection</strong><br />
      Locate traffic lights in images and video frames.
    </td>
    <td width="50%">
      <strong>🎨 Color Classification</strong><br />
      Classify each light as red, yellow or green.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🧠 Decision-Making</strong><br />
      Map the detected state to a driving decision based on traffic rules.
    </td>
    <td width="50%">
      <strong>⏱️ Temporal Smoothing</strong><br />
      Confirm a state via majority voting over the last 10 frames to avoid flickering decisions.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🔗 ROS 2 Integration</strong><br />
      Publish the light state and decision as ROS 2 topics.
    </td>
    <td width="50%">
      <strong>📊 Evaluation</strong><br />
      Measure precision, recall, confusion matrix, FPS and latency.
    </td>
  </tr>
</table>

> **Not part of the current scope:** traffic signs, pedestrians, lane detection and full vehicle control are listed under [Future Development](#future).

---

<a id="architecture"></a>
## ◈ 03 — SYSTEM ARCHITECTURE

```mermaid
flowchart TB
    A["📷 CAMERA / VIDEO / DATASET"] --> B["IMAGE INPUT"]
    B --> C["👁️ TRAFFIC LIGHT DETECTOR"]
    C --> D["🎨 COLOR CLASSIFIER"]
    D --> E["⏱️ TEMPORAL SMOOTHING"]
    E --> F["🧠 DECISION MODULE"]
    F --> G["🖥️ VISUALIZATION"]
    F --> H["ROS 2 TOPICS"]
    H --> I["🚗 VEHICLE RESPONSE (DEMO)"]

    style A fill:#172554,stroke:#38BDF8,color:#fff
    style C fill:#312E81,stroke:#8B5CF6,color:#fff
    style D fill:#164E63,stroke:#22D3EE,color:#fff
    style F fill:#14532D,stroke:#22C55E,color:#fff
```

### Core Modules

| MODULE | RESPONSIBILITY |
| :--- | :--- |
| **Image Input** | Reads frames from a video file, an image folder, or a ROS 2 camera topic |
| **Traffic Light Detector** | Finds traffic lights in the frame and returns bounding boxes |
| **Color Classifier** | Decides whether each light is red, yellow or green |
| **Temporal Smoothing** | Majority voting across the last 10 frames (minimum 6 votes) with a 75-frame hold |
| **Decision Module** | Converts the confirmed state into STOP / PREPARE_TO_STOP / GO / CONTINUE |
| **Visualization** | Draws boxes, labels and the decision HUD on the frame |
| **ROS 2 Interface** | Publishes the state and decision for other nodes |

---

<a id="how-detection-works"></a>
## ◈ 04 — HOW DETECTION WORKS

Each frame goes through these steps:

1. **Read** the frame (video file, image folder, or ROS 2 message converted with `cv_bridge`).
2. **Preprocess:** resize, apply Gaussian blur to reduce noise, and convert BGR → HSV.
3. **Detect** candidate lights using **YOLO11n (`models/yolo11n.onnx`)** / **HSV color thresholding + contour filtering**.
4. **Classify** the color by counting red, yellow, and green pixels inside each candidate in HSV space.
5. **Filter** false positives by size, shape (circularity/aspect ratio), and position in the frame.
6. **Smooth:** apply majority voting across the last `10` frames (`MIN_VOTES = 6`) and hold the last confirmed state for up to `75` frames when the light is temporarily occluded.
7. **Draw** the bounding box, color label, and driving decision on the frame.

**Why this approach:** Lightweight inference on CPU keeps the pipeline runnable without a dedicated GPU, while HSV color classification and temporal majority voting reduce flickering on noisy frames.

---

<a id="decision-logic"></a>
## ◈ 05 — DECISION LOGIC

| CONFIRMED STATE | DECISION | VEHICLE RESPONSE |
| :--- | :--- | :--- |
| `RED` | `STOP` | Linear velocity → 0 |
| `YELLOW` | `PREPARE_TO_STOP` | Reduce speed |
| `GREEN` | `GO` | Keep normal speed |
| `NONE` | `CONTINUE` | Keep speed, keep scanning |

> Instead of requiring `N` consecutive frames, the current `traffic-light-detection` branch uses **majority voting**: a color must appear in at least **6 out of the last 10 frames** (`HISTORY_LENGTH = 10`, `MIN_VOTES = 6`). When a traffic light is temporarily occluded, the system holds the last confirmed state for up to **75 frames** (`MAX_FRAMES_WITHOUT_LIGHT = 75`).

---

## ◈ 06 — TECHNOLOGY STACK

<p align="center">
  <img src="https://img.shields.io/badge/Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" alt="ROS 2" />
  <img src="https://img.shields.io/badge/Ubuntu_Linux-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Ubuntu" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnu-bash&logoColor=white" alt="Bash" />
</p>

| Layer | Technology | Role in Pipeline |
| :--- | :--- | :--- |
| **Core Language** | **Python 3** | Detection, classification, and decision logic |
| **Computer Vision** | **OpenCV**, **NumPy** | Preprocessing, HSV thresholding, contours, drawing |
| **Detection Model** | **YOLO11n (ONNX)** | Locating traffic lights (`models/yolo11n.onnx`) |
| **Robotics Middleware** | **ROS 2**, **`cv_bridge`** | Image topics, publishing state and decision |
| **Environment & Tooling** | **Windows PowerShell / Ubuntu Linux** | Local execution and virtual environment |

---

<a id="demo"></a>
## ◈ 07 — LIVE DEMO

**What the demo shows:**

- A driving video or camera stream as input.
- Traffic lights highlighted with bounding boxes and color labels.
- The system's decision (STOP / PREPARE TO STOP / GO) shown on screen.

---

## ◈ 08 — ROS 2 COMMUNICATION

| TOPIC | TYPE | DESCRIPTION |
| :--- | :--- | :--- |
| `/camera/image_raw` | `sensor_msgs/msg/Image` | Incoming camera frames |
| `/traffic_light_state` | `std_msgs/msg/String` | `RED` / `YELLOW` / `GREEN` / `NONE` |
| `/driving_decision` | `std_msgs/msg/String` | `STOP` / `PREPARE_TO_STOP` / `GO` / `CONTINUE` |
| `/traffic_light/image_annotated` | `sensor_msgs/msg/Image` | Frame with boxes and labels |
| `/cmd_vel` *(demo)* | `geometry_msgs/msg/Twist` | Vehicle velocity response |

> *Update this table to match the topics your final code actually uses.*

---

## ◈ 09 — TESTING LAB

| TEST | INPUT | EXPECTED RESULT | ACTUAL RESULT |
| :---: | :--- | :--- | :--- |
| **01** | No traffic light in view | `NONE`, decision `CONTINUE` | *Not recorded in repo* |
| **02** | Red light (`red_light.mp4`) | `RED`, decision `STOP` | *Not recorded in repo* |
| **03** | Yellow light (`yellow_light.mp4`) | `YELLOW`, decision `PREPARE_TO_STOP` | *Not recorded in repo* |
| **04** | Green light (`green_light.mp4`) | `GREEN`, decision `GO` | *Not recorded in repo* |
| **05** | Light changes red → green during the clip | Decision switches after majority vote | *Not recorded in repo* |
| **06** | Red objects that are not lights (cars, signs) | No false `RED` | *Not recorded in repo* |

### Performance Metrics

| METRIC | MEANING | VALUE |
| :--- | :--- | :--- |
| **Precision** (per color) | Share of detections that were correct | *Pending manual labeling (`data/labels.csv`)* |
| **Recall** (per color) | Share of real lights that were detected | *Pending manual labeling (`data/labels.csv`)* |
| **Confusion matrix** | Which colors get mixed up | *Pending manual labeling (`data/labels.csv`)* |
| **FPS** | Processing speed (Intel i5-1135G7, CPU only) | **17.0 FPS** |
| **Latency** | Time per processed frame (CPU only) | **58.7 ms** |

---

## ◈ 10 — PROJECT STRUCTURE

```text
Opencv_Robotics_Perception/
│
├── .gitignore
├── README.md
├── models/
│   └── yolo11n.onnx      # YOLO11n model
└── src/
    └── main.py           # pipeline (smoothing, decision & HUD in `traffic-light-detection` branch)
```

> *Note: Local sample clips (`red_light.mp4`, `green_light.mp4`, `yellow_light.mp4`, `night_traffic.mp4`) live under `data/samples/` and are ignored by Git.*

---

<a id="installation"></a>
## ◈ 11 — INSTALLATION

### Requirements

- Python 3
- Windows PowerShell (or Linux/Bash)
- OpenCV, NumPy, and `requirements.txt` dependencies

### Clone the Repository

```bash
git clone [https://github.com/muhamaaad/Opencv_Robotics_Perception.git](https://github.com/muhamaaad/Opencv_Robotics_Perception.git)
cd Opencv_Robotics_Perception
```

### Setup & Run (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\main.py
```

### Sample Clips (local `data/samples/`, git-ignored)

- `red_light.mp4`
- `green_light.mp4`
- `yellow_light.mp4`
- `night_traffic.mp4`

---

## ◈ 12 — DEVELOPMENT ROADMAP

- [X] Environment setup
- [X] Collect test images and driving clips
- [X] Traffic light detection
- [X] Red / yellow / green classification
- [X] Temporal smoothing
- [X] Decision logic
- [ ] On-screen visualization
- [X] ROS 2 node and topics
- [X] Performance testing
- [ ] Final demonstration

---

## ◈ 13 — KNOWN LIMITATIONS

- **Nighttime detection:** In `night_traffic.mp4`, traffic lights were detected in only **57 out of 240 frames (24%)**.
- **Partial bounding boxes:** Bounding boxes covering only part of a traffic light caused false `YELLOW` detections (a shape filter addresses this in the newer local version, not yet pushed to GitHub).
- **Temporary occlusion:** When a bus blocked the traffic light, the decision alternated rapidly between `GO` and `CONTINUE` (resolved by the 75-frame state hold).
- **No true depth:** Without camera calibration or depth sensors, distance to the stop line cannot be measured accurately.
- **CPU bottleneck:** Processing runs at ~**17.0 FPS** (**58.7 ms/frame**) on an Intel i5-1135G7 CPU, bottlenecked by YOLO inference.

---

<a id="future"></a>
## ◈ 14 — FUTURE DEVELOPMENT

- Traffic sign recognition.
- Pedestrian and obstacle detection.
- Lane detection.
- Distance estimation to the stop line.
- Integration into a full ADAS / autonomous driving decision system.

---

<a id="team"></a>
## ◈ 15 — THE TEAM

| NAME | ROLE | FOCUS |
| :--- | :--- | :--- |
| **Muhamad Egbaria** | Computer Vision Engineer | Detection, color classification, evaluation |
| **Tal Harush** | Robotics Engineer | Decision logic, ROS 2 integration, visualization |

Both developers contribute to integration, testing and documentation.

---

## ◈ 16 — REFERENCES

- [OpenCV Documentation](https://docs.opencv.org/)
- [ROS 2 Documentation](https://docs.ros.org/)
- [`cv_bridge` (ROS 2 vision_opencv)](https://github.com/ros-perception/vision_opencv)

---

<p align="center">
<img src="https://img.shields.io/badge/BUILT_WITH-PYTHON-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/POWERED_BY-ROS_2-22314E?style=flat-square"/>
<img src="https://img.shields.io/badge/VISION-OPENCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"/>
<br/><br/>
<strong>VISION//BOT</strong>
<br/>
<sub>Teaching autonomous vehicles to read the road.</sub>
</p>
