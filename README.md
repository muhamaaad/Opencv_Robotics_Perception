<h1 align="center">🚦 VISION//BOT</h1>
<p align="center"><strong>SEE THE LIGHT. UNDERSTAND IT. DECIDE.</strong></p>

<p align="center">
<img src="https://img.shields.io/badge/TOPIC-PERCEPTION-0B1220?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/COMPUTER_VISION-OPENCV-38BDF8?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/ROBOTICS-ROS_2-8B5CF6?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/STATUS-IN_DEVELOPMENT-22C55E?style=for-the-badge&labelColor=0B1220" />
</p>

<!-- TODO: Add docs/images/hero.gif once you have a working demo, then add this line back here:
<p align="center"><img src="docs/images/hero.gif" width="100%" alt="VISION BOT - Traffic Light Detection Demo" /></p>
-->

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
<a id="course-context"></a>
## ◈ 00 — COURSE CONTEXT

This project was developed as the final project for the course **Software Development for Intelligent Autonomous Vehicles (67006)**, taught by **Yuri Yurchenko**, under the **Perception** topic.

| | |
| :--- | :--- |
| **Course** | Software Development for Intelligent Autonomous Vehicles (67006) |
| **Lecturer** | Yuri Yurchenko |
| **Chosen topic** | Perception |
| **Environment** | Local Linux / Bash terminal (ROS 2 + OpenCV) |
| **Course concepts applied** | ROS 2 image topics, `cv_bridge`, OpenCV color spaces and image processing |
| **Provided by the course** | None (built and run locally) |
| **Built by us** | Traffic light detection, color classification, dynamic decision logic, `/traffic_light_state` & `/driving_decision` topics, testing |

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
| 🔴 **RED** | **STOP** before the stop line |
| 🟡 **YELLOW** | **PREPARE TO STOP** |
| 🟢 **GREEN** | **GO** with caution |
| ⚪ **NONE** | Continue, keep scanning |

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
      Confirm a state over several frames to avoid flickering decisions.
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
| **Temporal Smoothing** | Confirms the state over the last N frames |
| **Decision Module** | Converts the confirmed state into STOP / PREPARE / GO |
| **Visualization** | Draws boxes, labels and the decision on the frame |
| **ROS 2 Interface** | Publishes the state and decision for other nodes |

---

<a id="how-detection-works"></a>
## ◈ 04 — HOW DETECTION WORKS

Each frame goes through these steps:

1. **Read** the frame (video file, image folder, or ROS 2 message converted with `cv_bridge`).
2. **Preprocess:** resize, apply Gaussian blur to reduce noise, and convert BGR → HSV.
3. **Detect** candidate lights using **HSV color thresholding + contour / circle detection**.
4. **Classify** the color by counting red, yellow, and green pixels inside each candidate in HSV space.
5. **Filter** false positives by size, shape (circularity/aspect ratio), and position in the frame.
6. **Smooth:** keep the state confirmed over the last `N` consecutive frames (while allowing hard real-time safety overrides to bypass the buffer).
7. **Draw** the bounding box, color label, and driving decision on the frame.

**Why this approach:** Classical HSV thresholding with contour filtering is lightweight, runs in real time on a CPU without requiring a GPU or labeled training dataset, and is easy to tune via configuration parameters.
---

<a id="decision-logic"></a>
## ◈ 05 — DECISION LOGIC

| CONFIRMED STATE | DECISION | VEHICLE RESPONSE (DEMO) |
| :--- | :--- | :--- |
| `RED` | `STOP` | Linear velocity → 0 |
| `YELLOW` | `PREPARE_TO_STOP` | Reduce speed |
| `GREEN` | `GO` | Keep normal speed |
| `NONE` | `CONTINUE` | Keep speed, keep scanning |

> A state changes only after it is confirmed in [N] consecutive frames, so a single wrong frame does not change the decision.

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
| **Robotics Middleware** | **ROS 2**, **`cv_bridge`** | Image topics, publishing state and decision |
| **Environment & Tooling** | **Ubuntu Linux**, **Bash** | Local execution, virtual environment, setup scripts |
---

<a id="demo"></a>
## ◈ 07 — LIVE DEMO

<!-- TODO: Record a short screen capture, save it as docs/images/traffic-light-demo.gif and uncomment the block below. -->

<!--
<p align="center">
  <img src="docs/images/traffic-light-demo.gif" width="90%" alt="Traffic light detection demonstration" />
</p>
-->

**What the demo shows:**

- A driving video or camera stream as input.
- Traffic lights highlighted with bounding boxes and color labels.
- The system's decision (STOP / PREPARE TO STOP / GO) shown on screen.

> *Demo media will be added after the first working version.*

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
| **01** | No traffic light in view | `NONE`, decision `CONTINUE` | *TBD* |
| **02** | Red light | `RED`, decision `STOP` | *TBD* |
| **03** | Yellow light | `YELLOW`, decision `PREPARE_TO_STOP` | *TBD* |
| **04** | Green light | `GREEN`, decision `GO` | *TBD* |
| **05** | Light changes red → green during the clip | Decision switches after confirmation | *TBD* |
| **06** | Red objects that are not lights (cars, signs) | No false `RED` | *TBD* |

### Performance Metrics

| METRIC | MEANING | VALUE |
| :--- | :--- | :--- |
| **Precision** (per color) | Share of detections that were correct | *TBD* |
| **Recall** (per color) | Share of real lights that were detected | *TBD* |
| **Confusion matrix** | Which colors get mixed up | *TBD* |
| **FPS** | Processing speed | *TBD* |
| **Latency** | Time per processed frame | *TBD* |

> *Replace every TBD with your measured values after testing.*

---

## ◈ 10 — PROJECT STRUCTURE

```text
Opencv_Robotics_Perception/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── docs/
│   └── images/
│
├── data/
│   └── samples/          # test images and short driving clips
│
├── src/
│   ├── detector.py       # traffic light detection
│   ├── classifier.py     # red / yellow / green classification
│   ├── decision.py       # smoothing + decision logic
│   └── main.py           # runs the pipeline on a video or image folder
│
├── ros2_ws/
│   └── src/
│       └── traffic_light_perception/
│           ├── traffic_light_perception/
│           │   └── traffic_light_node.py
│           ├── launch/
│           ├── package.xml
│           └── setup.py
│
└── tests/
```

> *Adjust this tree to match your real folders.*

---

<a id="installation"></a>
## ◈ 11 — INSTALLATION

### Requirements

- Ubuntu Linux
- Python 3
- OpenCV and NumPy
- ROS 2 (Humble or Jazzy) and `cv_bridge`, for the ROS 2 part

### Clone the Repository

```bash
git clone https://github.com/muhamaaad/Opencv_Robotics_Perception.git
cd Opencv_Robotics_Perception
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run on a Video

```bash
python3 src/main.py --input data/samples/drive.mp4
```

### Run as a ROS 2 Node

```bash
cd ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash
colcon build
source install/setup.bash
ros2 run traffic_light_perception traffic_light_node
```

> *Replace these commands with the exact ones you ran if your file or package names differ.*

---

## ◈ 12 — DEVELOPMENT ROADMAP

- [ ] Environment setup
- [ ] Collect test images and driving clips
- [ ] Traffic light detection
- [ ] Red / yellow / green classification
- [ ] Temporal smoothing
- [ ] Decision logic
- [ ] On-screen visualization
- [ ] ROS 2 node and topics
- [ ] Performance testing
- [ ] Final demonstration

> *Change `[ ]` to `[x]` as you finish each step.*

---

## ◈ 13 — KNOWN LIMITATIONS

<!-- TODO: Replace with your real limitations. Honest limitations score better than none. -->

- Classical color thresholding is sensitive to lighting, night scenes and glare.
- Red car lights and red signs can be confused with a red traffic light.
- Very small or distant traffic lights are hard to detect.
- The camera gives no depth, so the distance to the stop line is not measured.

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
| **[Your name]** | Computer Vision Engineer | Detection, color classification, evaluation |
| **[Teammate name]** | Robotics Engineer | Decision logic, ROS 2 integration, visualization |

Both developers contribute to integration, testing and documentation.

---

## ◈ 16 — REFERENCES

- [The Construct: course catalog](https://app.theconstructsim.com/en/course/linux-robotics/details/#/Courses)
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
