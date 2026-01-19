#!/usr/bin/env python3

# Gives the angular velocity of the wheel when given linear velocity and angular speed of the robot


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
from geometry_msgs.msg import TwistStamped
import numpy as np


class simple_controller(Node):
    def __init__(self):
        super().__init__('simple_controller')


        self.declare_parameter('r',0.33) #wheel radius
        self.declare_parameter('D', 0.17) # robot Dia

        self.wheel_radius_ = self.get_parameter('r').get_parameter_value().double_value
        self.wheel_seperation_ = self.get_parameter('D').get_parameter_value().double_value

        self.get_logger().info('Wheel Radius: %f' %(self.wheel_radius_))
        self.get_logger().info('Wheel Seperation: %f' %(self.wheel_seperation_))


        #Publishes [W(R), W(L)]
        self.wheel_cmd_pub_ = self.create_publisher(Float64MultiArray, 'simple_vel_controller/commands', 10)

        #receives the [V, W]
        self.vel_sub_ = self.create_subscription(TwistStamped, 'bumperbot_controller/cmd_vel', self.vel_callback, 10)

        self.speed_conversion_ = np.array([[self.wheel_radius_/2, self.wheel_radius_/2],
                                           [self.wheel_radius_/self.wheel_seperation_, -self.wheel_radius_/self.wheel_seperation_],])


        #self.get_logger().info('The conversion matrix is: %f' %(self.speed_conversion_))

    def vel_callback(self, msg):

        robot_speed = np.array([[msg.twist.linear.x],
                                [msg.twist.angular.z]])
        wheel_speed = np.matmul(np.linalg.inv(self.speed_conversion_), robot_speed)
        wheel_speed_msg = Float64MultiArray()
        wheel_speed_msg.data = [wheel_speed[1,0],wheel_speed[0,0]]
        self.wheel_cmd_pub_.publish(wheel_speed_msg)
        self.get_logger().warn('Received and published')



def main():
    rclpy.init()
    controller = simple_controller()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

