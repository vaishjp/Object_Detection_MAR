import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2
from std_msgs.msg import String

class YoloNode(Node):
    def __init__(self):
        super().__init__('yolo_node')

        # Load YOLO model
        self.model = YOLO("yolov8n.pt")

        # Open webcam
        self.cap = cv2.VideoCapture(0)

        # ROS Publisher
        self.publisher_ = self.create_publisher(String, '/detection', 10)

        # Timer (~30 FPS)
        self.timer = self.create_timer(0.03, self.run_detection)

    def run_detection(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        # 🔥 YOLO Tracking
        results = self.model.track(frame, persist=True, conf=0.4)

        # Draw boxes
        annotated = results[0].plot()

        labels = []

        if results[0].boxes is not None:
            for box in results[0].boxes:

                # Class label
                cls_id = int(box.cls[0])
                label = self.model.names[cls_id]

                # Tracking ID
                track_id = int(box.id[0]) if box.id is not None else -1

                # Bounding box
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

                width = x2 - x1

                # 🔥 Distance estimation
                if width > 0:
                    distance = round(500 / width, 2)
                else:
                    distance = 0.0

                # Add label for ROS
                labels.append(f"{label}_ID{track_id}:{distance}m")

                # Draw distance on screen
                cv2.putText(annotated,
                            f"{distance}m",
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            (0, 255, 0),
                            2)

        # Publish detections
        msg = String()
        msg.data = ", ".join(labels)
        self.publisher_.publish(msg)

        # Log output
        self.get_logger().info(f"Detected: {msg.data}")

        # Show output
        cv2.imshow("YOLO Tracking + Distance", annotated)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    node = YoloNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
