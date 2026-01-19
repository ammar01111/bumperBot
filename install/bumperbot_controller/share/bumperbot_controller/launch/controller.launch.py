from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration 
from launch.conditions import IfCondition

def generate_launch_description():

    use_python_arg = DeclareLaunchArgument(
        'use_python',
        default_value = "True"
    )

    wheel_radius_arg = DeclareLaunchArgument(
        'r',
        default_value='0.033'
    )

    wheel_seperation_arg = DeclareLaunchArgument(
        'R',
        default_value='0.17'
    )

    use_python = LaunchConfiguration('use_python')
    wheel_radius = LaunchConfiguration('r')
    wheel_seperation = LaunchConfiguration('R')

    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        name='joint_state_broadcaster_spawner',
        arguments=[
            'joint_state_broadcaster',
            '--controller-manager',
            '/controller_manager'
            ]
    )

    simple_controller = Node(
        package='controller_manager',
        executable='spawner',
        name='velocity_controller',
        arguments=[
            'simple_velocity_controller',
            '--controller-manager',
            '/controller_manager'
            ]
    )    
    
    simple_controller_py = Node(
        package='bumperbot_controller',
        executable='simple_controller.py',
        parameters=[{'wheel_radius': wheel_radius,
                    'wheel_seperation': wheel_seperation}],
        condition=IfCondition(use_python)

    )

    return LaunchDescription([
        use_python_arg,
        wheel_radius_arg,
        wheel_seperation_arg,
        joint_state_broadcaster_spawner,
        simple_controller,
        simple_controller_py
    ])