#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Forwarder(Node):
    def __init__(self):
        super().__init__('forwarder')
        self.pub = self.create_publisher(Twist, '/pioneer/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.tick)

    def tick(self):
        msg = Twist()
        msg.linear.x = 0.4
        msg.angular.z = 0.0
        self.pub.publish(msg)
        self.get_logger().info('forward...')

def main():
    rclpy.init()
    node = Forwarder()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
