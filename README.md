# Differential-Drive Robot Simulation in ROS 2 and Gazebo

A ROS 2 and Gazebo simulation setup for a differential-drive mobile robot. The repository includes a robot description (URDF/Xacro), sensor and controller configuration, obstacle-avoidance examples, and teleoperation support.

### Tested environment
```
OS: Ubuntu 24.04 LTS
ROS 2: Jazzy Jalisco
Simulator: Gazebo Harmonic
```

### Prerequisites

[//]: # (Get latest ROS 2 version link)

Install [ROS 2](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) and [Colcon](https://colcon.readthedocs.io/en/released/user/installation.html)

Run the following command to install required ROS 2 dependencies:

```bash
sudo apt update && sudo apt install -y \
  ros-$ROS_DISTRO-robot-state-publisher \
  ros-$ROS_DISTRO-joint-state-publisher \
  ros-$ROS_DISTRO-ros-gz \
  ros-$ROS_DISTRO-navigation2 \
  ros-$ROS_DISTRO-nav2-bringup
```

---

## Convert a CAD assembly to URDF
* Create a robot model in Onshape.
* Model parts in separate Part Studios, then assemble them.
* Avoid subassemblies in the final assembly if you want each exported link to correspond to a single part. If necessary, use Onshape’s `Union` or `Boolean` tools to combine parts.
* Name joints consistently with the links they connect.
* Export the assembly as URDF and select STL (Binary) for mesh files.
* Extract the exported `meshes` and `urdf` directories into the robot description package.

> Onshape's URDF exporter does not add collision tags to the extracted links. Do it manually using the `add_collisions.py` script.
> ```
> cd robot_description/scripts
> python3 add_collisions.py robot.urdf robot_with_collisions.urdf
> ```
Check the generated URDF before using it. Verify mesh paths, link and joint names, inertial values, and collision geometry.

---

## Configure Gazebo plugins

Add the Gazebo plugins needed for your robot’s sensors and drive controller. Refer to these examples for plugin configuration: 
* [URDF Gazebo Harmonic sensors](https://github.com/maponarooo/URDF-Gazebo-Harmonic-sensors)
* [Gazebo simulation plugins and sensors](https://medium.com/@alitekes1/gazebo-sim-plugin-and-sensors-for-acquire-data-from-simulation-environment-681d8e2ad853)

The repository’s `robot_description/urdf/mobile_robot.urdf` provides another configuration example. Plugin names, topic names, and message types should match the bridge configuration used by your setup.

---

## Set up the workspace

Create a ROS 2 workspace and clone the repository:
```
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/sohamsarpotdar2001/mobile_robot.git
```

Copy your generated URDF into the package.
Edit the `robot_description/launch/rviz_view.launch.py` file to use the filename you copied.

Build the workspace and source its setup file:
```
cd ~/ros2_ws
colcon build
echo "source ~/ros2_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

View the robot in RViz
```
ros2 launch robot_description rviz_view.launch.py
```

---

## Gazebo Simulation

### Prepare the robot model for Gazebo

Copy the robot’s meshes into the description package, preserving any directory structure referenced by the URDF:
```
mv ~/meshes/* ~/ros2_ws/src/mobile_robot/robot_description/meshes
```

Generate an SDF file from the URDF:
```
cd ~/ros2_ws/src/mobile_robot/robot_description/urdf
gz sdf -p robot_with_collisions.urdf > robot.sdf
```
Inspect the output and check that the model’s links, joints, meshes, collision geometry, and plugin configuration are correct. Conversion may require manual SDF edits, especially for plugins or unsupported URDF elements.

Move the SDF into a model directory:
```
cd ~/ros2_ws/src/mobile_robot/robot_gazebo/models
mkdir -p robot
mv ~/ros2_ws/src/mobile_robot/robot_description/urdf/robot.sdf \
  robot/model.sdf
cp mobile_robot/model.config robot/model.config
```
Edit `robot/model.config` so its model name and SDF filename match the new model. For example, the model name should be `robot`, and the SDF filename should be `model.sdf`.

To inspect the model in Gazebo, make sure Gazebo can find the model and its mesh resources. For a source workspace, you can temporarily add the model directory to the resource path:
```
cp models/mobile_robot/model.config models/robot/model.config
```
Edit `model.config` to change the name of the model to `robot`

Inspect the generated SDF
```
export GZ_SIM_RESOURCE_PATH=$GZ_SIM_RESOURCE_PATH:~/ros2_ws/install/robot_description/share/
cd mobile_robot/robot_gazebo/models/robot
gz sim model.sdf
```

Check if all the links and joints are positioned properly. Look at the collision geometries by right-clicking the model -> View -> collisions.
Edit the sdf file accordingly if needed.

### Gazebo launch file
Edit the `robot_bringup/launch/robot_bringup.launch.py` file to change the `urdf_file` and `model_path` variables.
If your robot does not have a camera, remove the `ros_gz_image` variable.

Edit the `robot_bringup/config/bridge_config.yaml` file to change the topics according to the plugins configured in urdf file.

Launch the robot in gazebo
```
colcon build
ros2 launch robot_gazebo robot_bringup.launch.py
```
