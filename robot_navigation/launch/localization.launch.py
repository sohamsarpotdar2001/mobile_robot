import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    robot_bringup_dir = get_package_share_directory('robot_bringup')
    robot_navigation_dir = get_package_share_directory('robot_navigation')

    map_yaml_file = os.path.join(
        robot_bringup_dir,
        'maps',
        'robot_world.yaml',
    )
    
    rviz_config = os.path.join(
        robot_navigation_dir,
        'rviz',
        'amcl_config.rviz',
    )

    amcl_params_file = os.path.join(
        robot_navigation_dir,
        'config',
        'amcl_params.yaml',
    )

    map_server_cmd = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'yaml_filename': map_yaml_file,
            'use_sim_time': True,
        }],
    )

    amcl_cmd = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[amcl_params_file],
    )

    nav2_lifecycle_manager_cmd = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_map',
        output='screen',
        parameters=[{
            'autostart': True,
            'node_names': ['map_server', 'amcl'],
            'use_sim_time': True,
        }],
    )

    rviz_cmd = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config],
    )

    return LaunchDescription([
        map_server_cmd,
        amcl_cmd,
        nav2_lifecycle_manager_cmd,
        rviz_cmd,
    ])

