# SimulationExamples

A ROS workspace package containing autonomous navigation and obstacle avoidance nodes for simulated robot environments.

## Nodes

| Node | Description |
| :--- | :--- |
| `ObstacleAvoider.py` | Processes sensor or pose feedback and publishes motion commands to steer around obstacles. |

## Prerequisites

- A sourced ROS workspace (`~/BasicApplications_ws`)
- Python 3 with `rospy` available in the active ROS environment
- Executable permissions set on the Python script (`chmod +x ObstacleAvoider.py`)

## Build and Setup

```bash
cd ~/BasicApplications_ws
catkin build
source devel/setup.bash
```

## Running
For initializing the simulation:
```bash
roslaunch reactive_robot_sim reactive_robot_sim.launch  
```
For running the obstacle avoidance node:
```bash
rosrun SimulationExamples ObstacleAvoider.py
```