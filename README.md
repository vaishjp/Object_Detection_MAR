#  Intelligent Real-Time Object Detection, Tracking & Autonomous Decision System

##  Overview
This project implements a real-time intelligent robotic perception system using **ROS 2** and **Deep Learning (YOLOv8)**.  
The system detects objects, tracks them with unique IDs, estimates their distance, and makes autonomous decisions such as **STOP, SLOW, or MOVE**.

---

##  Features
-  Real-time object detection using YOLOv8  
-  Multi-object tracking with unique IDs  
-  Distance estimation using bounding box analysis  
-  Autonomous decision-making (STOP / SLOW / MOVE)  
-  ROS 2 modular architecture  
-  Live visualization using OpenCV  

---

## System Architecture

###  Pipeline Overview

[Camera Input]
↓
[YOLO Detection Node]
↓
[Object Tracking Module]
↓
[Distance Estimation]
↓
[ROS Topic: /detection]
↓
[Decision Node]
↓
[Final Output: STOP / SLOW / MOVE]


---

###  Node Communication (ROS 2)

| Node Name      |               Function                           |
|----------------|--------------------------------------------------|
| yolo_node      | Detects objects, tracks them, estimates distance |
| decision_node  | Receives detection data and decides robot action |

---

##  Tech Stack

### Software
- Python  
- ROS 2 (Humble)  
- OpenCV  
- YOLOv8 (Ultralytics)  

###  Libraries
- ultralytics  
- numpy  
- scipy  
- rclpy  

---

##  Methodology

The project follows a modular robotics pipeline using ROS 2, where each component is designed as an independent node communicating through topics.

###  Overall Workflow

1. The camera captures real-time video frames.
2. Frames are processed by the YOLO detection model.
3. Detected objects are tracked across frames using unique IDs.
4. The size of bounding boxes is used to estimate distance.
5. Detection data is published to a ROS topic (`/detection`).
6. The decision node subscribes to this topic and determines the robot’s action.

---

###  System Pipeline

Camera Input → YOLO Detection → Object Tracking → Distance Estimation → ROS Topic → Decision Node → Output Action

---

###  ROS Communication

- Publisher Node: `yolo_node`
  - Publishes detected objects and distance to `/detection`

- Subscriber Node: `decision_node`
  - Subscribes to `/detection` and makes decisions

---

##  Algorithms

### 1️) YOLO Object Detection Algorithm

**Description:**
YOLO (You Only Look Once) is a deep learning-based object detection algorithm that processes the entire image in a single forward pass.

**Working:**
- Input image is divided into grids
- Each grid predicts bounding boxes and class probabilities
- Final output includes:
  - Object class
  - Bounding box coordinates
  - Confidence score

**Why Used:**
- High speed (real-time performance)
- Good accuracy on CPU
- Suitable for live robotic systems

---

### 2️) Object Tracking Algorithm

**Description:**
Tracking is implemented using YOLOv8’s built-in tracking (`model.track()`), which assigns consistent IDs to objects across frames.

**Working:**
1. Detect objects in current frame
2. Compare with previous frame detections
3. Assign same ID if object matches (based on position and motion)
4. Maintain ID consistency over time

**Output Example:**
- person_ID1
- bottle_ID2

**Advantage:**
- Enables continuous monitoring of the same object
- Essential for real-time robotics

---

### 3️) Distance Estimation Algorithm

**Description:**
Distance is estimated using the inverse relationship between object size and distance from the camera.

**Formula:**
Distance ∝ 1 / Bounding Box Width

**Working:**
1. Extract bounding box coordinates
2. Calculate width = x2 - x1
3. Apply formula:
   Distance = k / width

(where k is a constant, experimentally set to ~500)

**Interpretation:**
- Larger box → Object is closer
- Smaller box → Object is farther

**Limitation:**
- Approximate method (no depth sensor)

---

### 4️) Decision-Making Algorithm

**Description:**
The decision node uses rule-based logic to determine robot actions.

**Logic:**

IF distance < 1.0 m:
    → STOP

ELSE IF distance between 1.0 m and 2.0 m:
    → SLOW

ELSE:
    → MOVE

**Working:**
1. Receive detection data from `/detection`
2. Parse object labels and distances
3. Apply threshold conditions
4. Output action in terminal

---

###  Summary of Algorithms

| Algorithm            | Purpose                         |
|---------------------|---------------------------------|
| YOLOv8              | Object detection               |
| Tracking Algorithm  | Assign unique IDs              |
| Distance Estimation | Estimate proximity             |
| Decision Logic      | Control robot behavior         |

---

## Outcome of Methodology

- Real-time perception achieved
- Continuous object tracking enabled
- Distance-based reasoning implemented
- Autonomous decision-making simulated

This modular approach ensures scalability and adaptability for real-world robotic systems.

##  Conclusion

This project successfully demonstrates the integration of deep learning and robotics to build an intelligent real-time perception and decision-making system. Using YOLOv8 and ROS 2, the system is capable of detecting objects, tracking them with unique IDs, estimating their distance, and making autonomous decisions based on environmental conditions.

The implementation highlights how a modular ROS-based architecture enables efficient communication between different components such as detection, tracking, and decision nodes. The system performs in real-time using only CPU resources, making it lightweight and practical for academic and basic robotic applications.

###  Key Learnings
- Understanding of ROS 2 node-based architecture and topic communication  
- Practical implementation of real-time object detection using deep learning  
- Integration of perception (vision) with decision-making logic  
- Handling real-time data streams and system synchronization  

###  Challenges Faced
- Managing ROS package structure and node execution  
- Resolving dependency conflicts (NumPy, SciPy, etc.)  
- Achieving stable tracking and consistent ID assignment  
- Performance limitations due to absence of GPU  

Overall, this project lays a strong foundation for developing advanced autonomous robotic systems and can be extended further for applications in surveillance, smart navigation, and industrial automation.
