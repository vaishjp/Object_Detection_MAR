import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class DecisionNode(Node):
    def __init__(self):
        super().__init__('decision_node')

        self.subscription = self.create_subscription(
            String,
            '/detection',
            self.callback,
            10)

        # Distance thresholds (meters)
        self.stop_distance = 1.0
        self.slow_distance = 2.0

    def callback(self, msg):
        data = msg.data

        if data == "":
            self.get_logger().info("✅ MOVE - No objects")
            return

        objects = data.split(", ")

        for obj in objects:
            try:
                name_id, dist = obj.split(":")
                distance = float(dist.replace("m", ""))

                # Decision logic
                if distance < self.stop_distance:
                    self.get_logger().info(f"🚨 STOP - {name_id} too close ({distance}m)")
                    return

                elif distance < self.slow_distance:
                    self.get_logger().info(f"⚠️ SLOW - {name_id} nearby ({distance}m)")
                    return

            except:
                continue

        self.get_logger().info("✅ MOVE - Path clear")

def main(args=None):
    rclpy.init(args=args)
    node = DecisionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
