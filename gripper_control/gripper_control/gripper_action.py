import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from control_msgs.action import GripperCommand
from rclpy.executors import MultiThreadedExecutor

import os
import time
import sys
from pymycobot.mycobot import MyCobot

class GripperActionServer(Node):
    def __init__(self):
        super().__init__('gripper_action_server')
        self._action_server = ActionServer(
            self, 
            GripperCommand, 
            'gripper_command', 
            self.execute_callback
        )
        self.get_logger().info("Gripper Action Server is up and running!")
        
        self.mc = MyCobot('/dev/ttyACM0',115200)
    
    async def execute_callback(self, goal_handle):
        #self.get_logger().info(f"Received goal: position={goal_handle.request.command.position}, max_effort={goal_handle.request.command.max_effort}")
        
        # Simulate gripper movement
        position = goal_handle.request.command.position
        max_effort = goal_handle.request.command.max_effort
        
        # Dummy simulation of reaching the position
        self.get_logger().info(f"Moving gripper to position {position} with max effort {max_effort}...")
        
        # set_gripper_value has some bug, just can close.
        self.mc.set_gripper_value(int(position), 70)
        time.sleep(5)
        
        # Sleep to simulate motion delay
        self.get_clock().sleep_for(rclpy.duration.Duration(seconds=2))
        
        # Assume success and return the result
        goal_handle.succeed()
        result = GripperCommand.Result()
        result.position = position  # Assume gripper reached desired position
        result.effort = max_effort  # Assume gripper applied max effort
        result.stalled = False  # Assume gripper did not stall
        result.reached_goal = True  # Assume gripper reached the goal
        
        self.get_logger().info("Gripper motion complete.")
        return result


def main(args=None):
    rclpy.init(args=args)
    node = GripperActionServer()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        node.get_logger().info("Shutting down Gripper Action Server.")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
