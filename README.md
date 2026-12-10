# BasicApplications_ws

A ROS Catkin workspace designed for ROS training and workshops, progressing from basic publish-subscribe communication to `turtlesim` motion control and simulated obstacle avoidance.

## Included Packages

| Package | Primary Node(s) | Training Focus |
| :--- | :--- | :--- |
| `PubSubExamples` | `BasicTextPublisher.py`, `BasicTextSubscriber.py`, `SyntheticData.py` | Topic publishing, subscribing, message logging, and synthetic data streams |
| `TurtlesimExamples` | `draw_square.py` | Velocity command publishing and trajectory control in `turtlesim` |
| `SimulationExamples` | `ObstacleAvoider.py` | Sensor or pose feedback handling and reactive obstacle avoidance in simulation |
| `reactive_robot_sim` | `reactive_robot_sim.launch` | Includes the robot simulation |
