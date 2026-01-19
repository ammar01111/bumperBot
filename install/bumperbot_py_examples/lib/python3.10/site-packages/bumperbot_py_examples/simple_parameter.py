import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from rclpy.parameter import Parameter


class SimpleParameterNode(Node):
    def __init__(self):
        super().__init__('simple_parameter_node')
        self.declare_parameter('simple_int_para', 27)
        self.declare_parameter('simple_string_para', 'ammr')
        
        self.add_on_set_parameters_callback(self.parameter_callback) # runs when parameters are changed

    def parameter_callback(self, params):
        result = SetParametersResult()
        
        for param in params:
            if param.name == 'simple_int_para' and param.type_ == Parameter.Type.INTEGER:
                self.get_logger().info(f'Simple int parameter changed to: {param.value}')
                result.successful = True
            elif param.name == 'simple_string_para' and param.type_ == Parameter.Type.STRING:
                self.get_logger().info(f'Simple string parameter changed to: {param.value}')
                result.successful = True
        return result

def main():
    rclpy.init()
    simple_parameter = SimpleParameterNode()
    rclpy.spin(simple_parameter)
    simple_parameter.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()