cmake_minimum_required(VERSION 3.8)
project(robot_navigation)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)

add_executable(obs_avoid src/obs_avoid.cpp)
ament_target_dependencies(obs_avoid rclcpp sensor_msgs geometry_msgs)

add_executable(scan_pub src/scan_pub.cpp)
ament_target_dependencies(scan_pub rclcpp sensor_msgs geometry_msgs)

add_executable(robot_teleop src/teleop_node.cpp)
ament_target_dependencies(robot_teleop rclcpp sensor_msgs geometry_msgs)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

install(DIRECTORY launch config rviz
  DESTINATION share/${PROJECT_NAME}
)

install(TARGETS
  obs_avoid
  scan_pub
  robot_teleop
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
