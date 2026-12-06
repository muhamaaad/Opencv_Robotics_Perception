<h1 align="center">🤖 VISION//BOT</h1>
<p align="center"><strong>SEE THE WORLD. UNDERSTAND IT. REACT.</strong></p>

<p align="center">
<img src="https://img.shields.io/badge/TOPIC-PERCEPTION-0B1220?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/COMPUTER_VISION-OPENCV-38BDF8?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/ROBOTICS-ROS_2-8B5CF6?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/STATUS-IN_DEVELOPMENT-22C55E?style=for-the-badge&labelColor=0B1220" />
</p>

<!-- TODO: Add docs/images/hero.gif once you have a working simulation. If the file does not exist yet, DELETE this block, otherwise GitHub shows a broken image. -->
<p align="center">
  <img src="docs/images/hero.gif" width="100%" alt="VISION BOT - Robot Perception Demo" />
</p>

<p align="center">
  <strong>A robot that doesn't just move. It sees.</strong>
  <br />
  Real-time obstacle detection and robotic perception powered by OpenCV, Python and ROS 2.
</p>

<p align="center">
<a href="#course-context">Course Context</a> •
<a href="#overview">Overview</a> •
<a href="#features">Features</a> •
<a href="#architecture">Architecture</a> •
<a href="#how-detection-works">Detection</a> •
<a href="#demo">Demo</a> •
<a href="#installation">Installation</a> •
<a href="#team">Team</a>
</p>

---

<a id="course-context"></a>
## ◈ 00 — COURSE CONTEXT

This project was developed as a school task for The Construct's course list, under the **Perception** topic.

| | |
| :--- | :--- |
| **Chosen topic** | Perception |
| **Course used** | **[COURSE NAME]** on [The Construct](https://app.theconstructsim.com/en/course/linux-robotics/details/#/Courses) |
| **Course concepts applied** | [e.g. ROS 2 image topics, `cv_bridge`, OpenCV image processing, Gazebo camera simulation] |
| **Provided by the course** | [e.g. base simulation, robot model, tutorial code] |
| **Built by us** | [e.g. obstacle detection logic, `/obstacle_detected` topic, stop behavior, testing] |

> The robot's stop reaction exists only to **demonstrate that the perception output works**. The focus of this project is perception, not navigation.

---

<a id="overview"></a>
## ◈ 01 — OVERVIEW

**VISION//BOT** is a computer vision and robotic perception project that gives a simulated mobile robot the ability to understand its surroundings.

A virtual RGB camera streams images into ROS 2. An OpenCV perception node processes each frame, identifies potential obstacles, and publishes the detection results. A simple controller listens to those results and stops the robot when an obstacle is detected.

> **The mission is simple:** turn raw camera images into useful robotic information.

### The Pipeline

| INPUT | PROCESSING | OUTPUT |
| :--- | :--- | :--- |
| 📷 **Camera Feed** | 👁️ **OpenCV** | 🎯 **Obstacle Detection** |
| RGB images | Image processing | Bounding boxes |
| ROS 2 messages | Perception node | Detection topic and robot response |

---

<a id="features"></a>
## ◈ 02 — FEATURES

<table>
  <tr>
    <td width="50%">
      <strong>👁️ Computer Vision</strong><br />
      Process camera images using OpenCV and Python.
    </td>
    <td width="50%">
      <strong>🚧 Obstacle Detection</strong><br />
      Identify obstacles in the robot's field of view.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🔗 ROS 2 Integration</strong><br />
      Exchange perception data between independent ROS 2 nodes.
    </td>
    <td width="50%">
      <strong>📦 Visual Output</strong><br />
      Display bounding boxes, labels and detection status.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🛑 Robot Response</strong><br />
      Publish a stop command when an obstacle is detected.
    </td>
    <td width="50%">
      <strong>📊 Evaluation</strong><br />
      Measure accuracy, precision, recall, FPS and latency.
    </td>
  </tr>
</table>

> **Not part of the current scope:** YOLO-based classification, tracking and navigation are listed under [Future Development](#future).

---

<a id="architecture"></a>
## ◈ 03 — SYSTEM ARCHITECTURE

The system is built around a modular perception pipeline.

```mermaid
flowchart TB
    A["🤖 SIMULATED ROBOT"] --> B["📷 RGB CAMERA"]
    B --> C["ROS 2 IMAGE TOPIC"]
    C --> D["👁️ OPENCV PERCEPTION NODE"]
    D --> E["IMAGE PROCESSING"]
    E --> F["🎯 OBSTACLE DETECTION"]
    F --> G["DETECTION RESULTS"]
    G --> H["ROS 2 COMMUNICATION"]
    H --> I["🛑 ROBOT CONTROLLER"]
    G --> J["📊 LIVE VISUALIZATION"]
    I --> K["ROBOT RESPONSE"]

    style A fill:#172554,stroke:#38BDF8,color:#fff
    style D fill:#312E81,stroke:#8B5CF6,color:#fff
    style F fill:#164E63,stroke:#22D3EE,color:#fff
    style I fill:#14532D,stroke:#22C55E,color:#fff
```

### Core Modules

| MODULE | RESPONSIBILITY |
| :--- | :--- |
| **Camera Interface** | Receives visual data from the simulated camera |
| **Image Processor** | Converts and preprocesses incoming images |
| **Perception Engine** | Detects obstacles |
| **ROS 2 Interface** | Publishes detection information |
| **Robot Controller** | Handles the basic stop reaction |
| **Visualization** | Displays detection results in real time |

---

<a id="how-detection-works"></a>
## ◈ 04 — HOW DETECTION WORKS

<!-- TODO: Edit this section so it matches exactly what your obstacle_detector.py does. -->

The perception node processes every incoming frame in these steps:

1. **Convert** the ROS 2 image message to an OpenCV image using `cv_bridge`.
2. **Preprocess** the frame: resize, convert color space (BGR → HSV or grayscale), and blur to reduce noise.
3. **Segment** potential obstacles using [color thresholding / edge detection / background subtraction: *choose the method you used*].
4. **Clean up** the mask with morphological operations (erode and dilate).
5. **Find contours** and filter them by minimum area to remove noise.
6. **Draw** bounding boxes and labels on the frame.
7. **Publish** the result on `/obstacle_detected` and the annotated image for visualization.

**Why this approach:** [Write 1 or 2 sentences, e.g. it is lightweight, runs in real time on a CPU, and needs no training data.]

---

## ◈ 05 — TECHNOLOGY STACK

<p align="center">
  <img src="https://img.shields.io/badge/Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" alt="ROS 2" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Gazebo-FF6F00?style=for-the-badge&logoColor=white" alt="Gazebo" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Ubuntu_Linux-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Ubuntu" />
</p>

| Layer | Technology | Role in Pipeline |
| :--- | :--- | :--- |
| **Core Language** | **Python 3** | ROS 2 nodes and computer vision logic |
| **Computer Vision** | **OpenCV**, **NumPy** | Preprocessing, segmentation, contour and obstacle detection |
| **Robotics Middleware** | **ROS 2**, **`cv_bridge`** | Node communication, topics, ROS ↔ OpenCV image conversion |
| **Simulation and Visualization** | **Gazebo**, **RViz 2** | Virtual robot and camera, real-time data display |

---

<a id="demo"></a>
## ◈ 06 — LIVE DEMO

<!-- TODO: Record a short screen capture of the simulation, save it as docs/images/obstacle-detection.gif and uncomment the block below. -->

<!--
<p align="center">
  <img src="docs/images/obstacle-detection.gif" width="90%" alt="Obstacle detection demonstration" />
</p>
-->

**What the demo shows:**

- Live camera input from the simulated robot.
- Detected obstacles highlighted with bounding boxes.
- Detection labels and status.
- The robot stopping when an obstacle is detected.

> *Demo media will be added after the first working simulation.*

---

## ◈ 07 — ROS 2 COMMUNICATION

| TOPIC | TYPE | DESCRIPTION |
| :--- | :--- | :--- |
| `/camera/image_raw` | `sensor_msgs/msg/Image` | Incoming camera frames |
| `/obstacle_detected` | `std_msgs/msg/Bool` | Obstacle detection status |
| `/cmd_vel` | `geometry_msgs/msg/Twist` | Robot velocity commands |
| `/detections` *(optional)* | [custom message or `vision_msgs`, to be decided] | Detected object details |

> *Update this table to match the topics your final code actually uses.*

---

## ◈ 08 — TESTING LAB

The system is evaluated under four scenarios.

| TEST | ENVIRONMENT | EXPECTED RESULT | ACTUAL RESULT |
| :---: | :--- | :--- | :--- |
| **01** | Empty environment | No obstacle warning | *TBD* |
| **02** | Single obstacle | Correct obstacle detection | *TBD* |
| **03** | Multiple obstacles | Multiple detections | *TBD* |
| **04** | Moving obstacle | Continuous detection updates | *TBD* |

### Performance Metrics

| METRIC | MEANING | VALUE |
| :--- | :--- | :--- |
| **Accuracy** | Share of correct detections | *TBD* |
| **Precision** | Reliability of positive detections | *TBD* |
| **Recall** | Share of real obstacles detected | *TBD* |
| **FPS** | Processing speed | *TBD* |
| **Latency** | Time per processed frame | *TBD* |

> *Replace every TBD with your measured values after testing.*

---

## ◈ 09 — PROJECT STRUCTURE

```text
Opencv_Robotics_Perception/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── docs/
│   └── images/
│       ├── hero.gif
│       └── obstacle-detection.gif
│
├── ros2_ws/
│   └── src/
│       └── robot_perception/
│           ├── robot_perception/
│           │   ├── camera_subscriber.py
│           │   ├── obstacle_detector.py
│           │   └── robot_controller.py
│           ├── launch/
│           ├── config/
│           ├── package.xml
│           └── setup.py
│
├── simulation/
│   ├── worlds/
│   └── models/
│
└── tests/
```

> *Adjust this tree to match your real folders.*

---

<a id="installation"></a>
## ◈ 10 — INSTALLATION

### Requirements

- Ubuntu Linux
- ROS 2 (Humble or Jazzy)
- Python 3
- OpenCV and NumPy
- Gazebo
- RViz 2
- `cv_bridge`
- `colcon`

### Clone the Repository

```bash
git clone https://github.com/muhamaaad/Opencv_Robotics_Perception.git
cd Opencv_Robotics_Perception
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Build the ROS 2 Workspace

```bash
cd ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash
colcon build
source install/setup.bash
```

### Launch the Simulation

```bash
ros2 launch robot_perception simulation.launch.py
```

### Start the Perception Node

```bash
ros2 run robot_perception obstacle_detector
```

> *Replace these commands with the exact ones you ran if your package or launch file names differ.*

---

## ◈ 11 — DEVELOPMENT ROADMAP

- [ ] Environment setup
- [ ] Robot simulation
- [ ] Camera integration
- [ ] ROS 2 image subscription
- [ ] OpenCV image processing
- [ ] Obstacle detection
- [ ] Bounding box visualization
- [ ] ROS 2 detection publishing
- [ ] Robot response (stop command)
- [ ] Performance testing
- [ ] Final demonstration

> *Change `[ ]` to `[x]` as you finish each step.*

---

## ◈ 12 — KNOWN LIMITATIONS

<!-- TODO: Replace with your real limitations. Honest limitations score better than none. -->

- Detection works on a simulated camera and has not been tested on real hardware.
- Classical OpenCV methods can be sensitive to lighting and background color.
- The camera gives no depth information, so obstacle distance is not measured.

---

<a id="future"></a>
## ◈ 13 — FUTURE DEVELOPMENT

- YOLO-based object detection and classification.
- Real-time object tracking.
- Depth estimation and distance measurement.
- Better robustness under changing lighting.
- Integration with autonomous navigation (Nav2).

---

<a id="team"></a>
## ◈ 14 — THE TEAM

| NAME | ROLE | FOCUS |
| :--- | :--- | :--- |
| **[Your name]** | Computer Vision Engineer | OpenCV, image processing, obstacle detection |
| **[Teammate name]** | Robotics Engineer | ROS 2, Gazebo, camera integration, robot control |

Both developers contribute to integration, testing and documentation.

---

## ◈ 15 — REFERENCES

- [The Construct: course catalog](https://app.theconstructsim.com/en/course/linux-robotics/details/#/Courses)
- [OpenCV Documentation](https://docs.opencv.org/)
- [ROS 2 Documentation](https://docs.ros.org/)
- [Gazebo Documentation](https://gazebosim.org/docs)
- [`cv_bridge` (ROS 2 vision_opencv)](https://github.com/ros-perception/vision_opencv)

---

<p align="center">
<img src="https://img.shields.io/badge/BUILT_WITH-PYTHON-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/POWERED_BY-ROS_2-22314E?style=flat-square"/>
<img src="https://img.shields.io/badge/VISION-OPENCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"/>
<br/><br/>
<strong>VISION//BOT</strong>
<br/>
<sub>Giving machines the ability to see.</sub>
</p>
