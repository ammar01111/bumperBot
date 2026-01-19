#!/usr/bin/env python3

import rclpy
from rclpy.node import Node





class simple_controller(Node):
    def __init__(self):
        super().__init__('simple_controller')


        self.declare_parameter('r',0.33) #wheel radius
        self.declare_parameter('R', 0.17) # robot Dia

        self.wheel_radius_ = self.get_parameter('r').get_parameter_value
        self.wheel_seperation_ = self.get_parameter('R').get_parameter_value

        self.get_logger().info('Wheel Radius: %f' %(self.wheel_radius_))
        self.get_logger().info('Wheel Seperation: %f' %(self.wheel_seperation_))



def main():
    rclpy.init()
    controller = simple_controller()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

