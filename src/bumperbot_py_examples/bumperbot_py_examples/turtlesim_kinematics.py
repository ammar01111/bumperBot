import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
import math

class SimpleTurtleKinematics(Node):
    def __init__(self):
        super().__init__("simple_turtlesim_kinematics")

        self.turtle1_pos_sub = self.create_subscription(Pose,'/turtle1/pose',self.turtle1PoseCallback, 10)
        self.turtle2_pos_sub = self.create_subscription(Pose,'/turtle2/pose',self.turtle2PoseCallback, 10)


        self.last_turtle1_pose = Pose()
        self.last_turtle2_pose = Pose()

    def turtle1PoseCallback(self, msg):
        self.last_turtle1_pose = msg

    def turtle2PoseCallback(self, msg):
        self.last_turtle2_pose = msg


        Tx = self.last_turtle2_pose.x - self.last_turtle1_pose.x
        Ty = self.last_turtle2_pose.y - self.last_turtle1_pose.y

        angle_rad = self.last_turtle2_pose.theta - self.last_turtle1_pose.theta
        angle_deg = 180 * angle_rad / 3.14

        self.get_logger().info('''\n
                                Translational Displacement \n
                                Tx : %f \n
                                Ty : %f \n
                                Rotational Displacement \n
                                Angle : %f\n
                                Rotational Matrix \n
                                |R11    R12| : |%f      %f|\n
                                |R13    R14| : |%f      %f|\n
                            ''' %(Tx, Ty, angle_deg, math.cos(angle_rad), -math.sin(angle_rad), math.sin(angle_rad), math.cos(angle_rad)))

def main():
    rclpy.init()
    turtle_kinametics = SimpleTurtleKinematics()
    rclpy.spin(turtle_kinametics)
    turtle_kinametics.destroy_node()
    rclpy.shutdown()



if __name__ == '__main__':
    main()

