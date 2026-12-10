import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument, AppendEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    robot_gazebo_path = get_package_share_directory('robot_gazebo')
    robot_description_path = get_package_share_directory('robot_description')
    robot_bringup_path = get_package_share_directory('robot_bringup')
    ros_gz_sim = get_package_share_directory('ros_gz_sim')
    yaml_path = os.path.join(robot_bringup_path, 'config', 'bridge_config.yaml')

    urdf_file = os.path.join(
        robot_description_path,
        'urdf',
        'mobile_robot.urdf'
    )

    gazebo_sim_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                robot_gazebo_path,
                'launch',
                'gazebo_sim.launch.py'
            )
        )
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {
                'robot_description':
                    open(urdf_file).read()
            }
        ],
        output='screen'
    )

    ros_gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '--ros-args',
            '-p',
            f'config_file:={yaml_path}',
        ],
        output='screen'
    )

    ros_gz_image = Node(
        package='ros_gz_image',
        executable='image_bridge',
        arguments=[
            '/camera/image',
            '/camera/depth_image',
        ],
        output='screen'
    )

    return LaunchDescription([
        gazebo_sim_cmd,
        robot_state_publisher,
        ros_gz_bridge,
        ros_gz_image
    ])

