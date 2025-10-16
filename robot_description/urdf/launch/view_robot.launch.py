from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', '', '--ros-args', '--param', 'robot_description:='
                       + open('/home/shiva/ros2_ws/src/robot_description/robot_description/urdf/two_link_robot.urdf').read()]
        )
    ])
