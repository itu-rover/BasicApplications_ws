# PubSubExamples

A ROS workspace package containing foundational publish-subscribe and synthetic data generation nodes for testing, prototyping, and verifying topic communication.

## Nodes

| Node | Description |
| :--- | :--- |
| `BasicTextPublisher.py` | Publishes text messages to a ROS topic at a configured rate. |
| `BasicTextSubscriber.py` | Subscribes to a text topic and logs incoming messages to the console. |
| `SyntheticData.py` | Generates and publishes synthetic data streams. |

## Prerequisites

- A sourced ROS workspace (`~/BasicApplications_ws`)
- Python 3 with `rospy` available in the active ROS environment
- Executable permissions set on the Python scripts (`chmod +x *.py`)

## Build and Setup

```bash
cd ~/BasicApplications_ws
catkin build
source devel/setup.bash
```
## Run
```bash
rosrun PubSubExamples BasicTextPublisher.py
```
```bash
rosrun PubSubExamples BasicTextSubscriber.py 
```
```bash
rosrun PubSubExamples SyntheticData.py
```