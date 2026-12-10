# TurtlesimExamples

A ROS workspace package containing motion control nodes for `turtlesim`, focused on driving the turtle through structured trajectories such as a square path.

## Nodes

| Node | Description |
| :--- | :--- |
| `draw_square.py` | Publishes velocity commands to `turtlesim` to drive the turtle along a square trajectory. |

## Prerequisites

- A sourced ROS workspace (`~/BasicApplications_ws`)
- `turtlesim` installed and available in the ROS environment
- Python 3 with `rospy` available in the active ROS environment
- Executable permissions set on the Python script (`chmod +x draw_square.py`)

## Build and Setup

```bash
cd ~/BasicApplications_ws
catkin build
source devel/setup.bash
```
## Running
For initializing the 'turtlesim':
```bash
rosrun turtlesim turtlesim_node
```
For drawing the squares:
```bash
rosrun TurtlesimExamples draw_square.py
```