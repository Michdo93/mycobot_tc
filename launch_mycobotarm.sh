#!/bin/bash

# Source ROS 2 setup
source /opt/ros/humble/setup.bash
source /home/fastbot/ros2_ws/install/setup.bash

# Set RMW implementation
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

# Set CycloneDDS configuration
export CYCLONEDDS_URI=file:///var/lib/theconstruct.rrl/cyclonedds_husarnet.xml

# Launch MyCobot Arm Drivers
ros2 launch mycobot_280_description bringup.launch.py

# Launch Gripper
#ros2 run gripper_controller gripper_action_node
