"""Spawn ros2_control controllers for tyson."""

from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():
    config = PathJoinSubstitution([FindPackageShare("tyson_description"), "config", "controllers.yaml"])
    joint_state = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster", "--param-file", config, "--controller-manager", "/controller_manager"],
        output="screen",
    )
    diff_drive = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["diff_drive_controller", "--param-file", config, "--controller-manager", "/controller_manager"],
        output="screen",
    )
    return LaunchDescription([joint_state, diff_drive])
