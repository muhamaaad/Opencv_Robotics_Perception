<h1 align="center">🤖 VISION//BOT</h1>
<p align="center"><strong>SEE THE WORLD. UNDERSTAND IT. REACT.</strong></p>

<p align="center">
<img src="https://img.shields.io/badge/PROJECT-ROBOTICS-0B1220?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/COMPUTER_VISION-OPENCV-38BDF8?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/ROBOTICS-ROS_2-8B5CF6?style=for-the-badge&labelColor=0B1220" />
<img src="https://img.shields.io/badge/STATUS-IN_DEVELOPMENT-22C55E?style=for-the-badge&labelColor=0B1220" />
</p>
<p align="center">
  <img src="docs/images/hero.gif" width="100%" alt="VISION BOT - Autonomous Robot Perception Demo" />
</p>

<p align="center">
  <strong>A robot that doesn't just move. It sees.</strong>
  <br />
  Real-time obstacle detection and robotic perception powered by OpenCV, Python and ROS 2.
</p>

<p align="center">
<a href="#overview">Overview</a> •
<a href="#features">Features</a> •
<a href="#architecture">Architecture</a> •
<a href="#demo">Demo</a> •
<a href="#installation">Installation</a> •
<a href="#team">Team</a>
</p>

---

<a id="overview"></a>
## ◈ 01 — OVERVIEW

**VISION//BOT** is a computer vision and robotic perception project designed to give a simulated mobile robot the ability to understand its surroundings.

Using a virtual RGB camera, OpenCV processes visual information, identifies potential obstacles, and extracts meaningful detection data. ROS 2 connects the perception pipeline with the robot's control system, allowing it to react to objects detected in its environment.

> **The mission is simple:** Turn raw camera images into intelligent robotic actions.

### The Pipeline

| INPUT | PROCESSING | OUTPUT |
| :--- | :--- | :--- |
| 📷 **Camera Feed** | 👁️ **OpenCV** | 🎯 **Object Detection** |
| RGB Images | Image Processing | Bounding Boxes |
| ROS 2 Messages | Perception Node | Robot Response |

---

<a id="features"></a>
## ◈ 02 — FEATURES

<table>
  <tr>
    <td width="50%">
      <strong>👁️ Computer Vision</strong><br />
      Process live camera images using OpenCV and Python.
    </td>
    <td width="50%">
      <strong>🚧 Obstacle Detection</strong><br />
      Identify potential obstacles in the robot's field of view.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>🎯 Object Recognition</strong><br />
      Detect and optionally classify objects using YOLO.
    </td>
    <td width="50%">
      <strong>🔗 ROS 2 Integration</strong><br />
      Exchange perception data between independent ROS 2 nodes.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>📦 Visual Detection</strong><br />
      Display bounding boxes, labels and detection information.
    </td>
    <td width="50%">
      <strong>🛑 Robot Response</strong><br />
      Trigger a stop command or basic avoidance behavior.
    </td>
  </tr>
</table>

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
| **Camera Interface** | Captures visual data from the environment |
| **Image Processor** | Converts and processes incoming images |
| **Perception Engine** | Detects obstacles and objects |
| **ROS 2 Interface** | Publishes detection information |
| **Robot Controller** | Handles basic robot reactions |
| **Visualization** | Displays detection results in real time |

---

## ◈ 04 — TECHNOLOGY STACK

<!-- <p align="center">
<img src="https://skillicons.dev/icons?i=python,opencv,linux,git,github" alt="Technology stack" />
</p>
| Technology | Purpose |
| :--- | :--- |
| **Python 3** | Main programming language |
| **OpenCV** | Computer vision and image processing |
| **ROS 2** | Robotics middleware |
| **cv_bridge** | ROS image conversion |
| **Gazebo** | Simulation environment |
| **RViz 2** | Robotics visualization |
| **NumPy** | Numerical operations |
| **YOLO** | Optional advanced object detection | -->
## ◈ 04 — TECHNOLOGY STACK

<p align="center">
  <img src="https://img.shields.io/badge/Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/ROS_2-22314E?style=for-the-badge&logo=ros&logoColor=white" alt="ROS 2" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Gazebo-FF6F00?style=for-the-badge&logo=gazebo&logoColor=white" alt="Gazebo" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Ubuntu_Linux-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Ubuntu" />
</p>

| Layer | Technology | Role in Pipeline |
| :--- | :--- | :--- |
| **Core Language** | **Python 3** | Primary implementation for ROS 2 nodes and CV logic |
| **Computer Vision** | **OpenCV**, **NumPy** | Frame preprocessing, segmentation, contour & obstacle detection |
| **Robotics Middleware** | **ROS 2**, **`cv_bridge`** | Node communication, topic pub/sub, ROS↔OpenCV image conversion |
| **Simulation & Viz** | **Gazebo**, **RViz 2** | Virtual robot/camera simulation and real-time data visualization |
| **Optional AI** | **YOLO** | Extended object classification (phase 2 enhancement) |
---

<a id="demo"></a>
## ◈ 05 — LIVE DEMO

<p align="center">
  <img src="docs/images/obstacle-detection.gif" width="90%" alt="Obstacle detection demonstration" />
</p>

**What to look for:**

- Live camera input.
- Detected objects highlighted with bounding boxes.
- Detection labels and status.
- Robot reaction to detected obstacles.

> *Demo media will be added after the first working simulation.*

---

## ◈ 06 — ROS 2 COMMUNICATION

The perception pipeline communicates through ROS 2 topics.

| TOPIC | TYPE | DESCRIPTION |
| :--- | :--- | :--- |
| `/camera/image_raw` | `sensor_msgs/msg/Image` | Incoming camera frames |
| `/detections` | Custom / detection message | Detected objects |
| `/obstacle_detected` | `std_msgs/msg/Bool` | Obstacle detection status |
| `/cmd_vel` | `geometry_msgs/msg/Twist` | Robot velocity commands |

> *Final topic types and message definitions will be documented according to the implemented system.*

---

## ◈ 07 — TESTING LAB

The system will be evaluated under four different scenarios.

| TEST | ENVIRONMENT | EXPECTED RESULT |
| :---: | :--- | :--- |
| **01** | Empty environment | No obstacle warning |
| **02** | Single obstacle | Correct obstacle detection |
| **03** | Multiple obstacles | Multiple detections |
| **04** | Moving obstacle | Continuous detection updates |

### Performance Metrics

```text
Detection Accuracy    → Correct obstacle detections
Precision             → Reliability of positive detections
Recall                → Percentage of detected obstacles
FPS                   → Processing speed
Processing Latency    → Time per processed frame
```

> *Actual performance values will be published after testing.*

---

## ◈ 08 — PROJECT STRUCTURE

```text
VISION-BOT/
│
├── README.md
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
│           │
│           ├── launch/
│           ├── config/
│           ├── package.xml
│           └── setup.py
│
├── simulation/
│   ├── worlds/
│   └── models/
│
├── tests/
│
├── requirements.txt
└── .gitignore
```

---

<a id="installation"></a>
## ◈ 09 — INSTALLATION

### Requirements

- Ubuntu Linux
- ROS 2 (Humble or Jazzy)
- Python 3
- OpenCV
- Gazebo
- RViz 2
- `cv_bridge`
- `colcon`

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/VISION-BOT.git
cd VISION-BOT
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Build ROS 2 Workspace

```bash
cd ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash
colcon build
source install/setup.bash
```

### Launch Simulation

```bash
ros2 launch robot_perception simulation.launch.py
```

### Start Perception

```bash
ros2 run robot_perception obstacle_detector
```

> *These commands represent the planned setup. Update them to match the actual ROS 2 package and launch files.*

---

## ◈ 10 — DEVELOPMENT ROADMAP

Environment setup
Robot simulation
Camera integration
ROS 2 image subscription
OpenCV image processing
Obstacle detection
Bounding box visualization
ROS 2 detection publishing
Robot response
Performance testing
Final demonstration

---

<a id="team"></a>
## ◈ 11 — THE TEAM

Two developers. One robotic vision system.

| ROLE | FOCUS |
| :--- | :--- |
| **Computer Vision Engineer** | OpenCV, image processing, object detection |
| **Robotics Engineer** | ROS 2, Gazebo, camera integration, robot control |

Both developers contribute to integration, testing, and documentation.

---

## ◈ 12 — FUTURE DEVELOPMENT

The project may be extended with:

- YOLO-based object detection.
- Real-time object tracking.
- Depth estimation.
- Distance measurement.
- Improved detection under changing lighting conditions.
- Integration with autonomous navigation.
- More advanced obstacle avoidance.

---

## ◈ 13 — REFERENCES

OpenCV Documentation
ROS 2 Documentation
Gazebo Documentation
Nav2 Documentation
The Construct

<p align="center">
<br/>
<img src="https://img.shields.io/badge/BUILT_WITH-PYTHON-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/POWERED_BY-ROS_2-22314E?style=flat-square"/>
<img src="https://img.shields.io/badge/VISION-OPENCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"/>
<br/><br/>
<strong>VISION//BOT</strong>
<br/>
<sub>Giving machines the ability to see.</sub>
<br/><br/>
<sub>Robotics • Computer Vision • Perception</sub>
</p>
