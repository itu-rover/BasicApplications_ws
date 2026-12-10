#!/usr/bin/env python3
import math
import rospy
from geometry_msgs.msg import Twist


def draw_square():
    # Initialize the node with the name 'turtlesim_square'
    rospy.init_node('turtlesim_square', anonymous=True)

    # Create a publisher to send velocity commands to the turtle
    cmd_vel_pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)

    # Set loop rate to 10 Hz for smooth motion control
    rate = rospy.Rate(10)

    # Define motion parameters for a square
    linear_speed = 1.0          # m/s forward speed
    side_length = 2.0           # meters per side
    move_duration = side_length / linear_speed

    angular_speed = 1.0         # rad/s turning speed
    turn_angle = math.pi / 2.0  # 90 degrees in radians
    turn_duration = turn_angle / angular_speed

    # Wait briefly to ensure publisher and turtlesim subscriber are connected
    rospy.sleep(1.0)

    for side in range(4):
        if rospy.is_shutdown():
            break

        rospy.loginfo("Drawing side %d of 4", side + 1)

        # Move forward in a straight line
        move_cmd = Twist()
        move_cmd.linear.x = linear_speed
        move_cmd.angular.z = 0.0

        start_time = rospy.Time.now().to_sec()
        while not rospy.is_shutdown() and (rospy.Time.now().to_sec() - start_time) < move_duration:
            cmd_vel_pub.publish(move_cmd)
            rate.sleep()

        # Stop forward motion before turning
        stop_cmd = Twist()
        cmd_vel_pub.publish(stop_cmd)
        rospy.sleep(0.2)

        # Rotate 90 degrees counter-clockwise
        turn_cmd = Twist()
        turn_cmd.linear.x = 0.0
        turn_cmd.angular.z = angular_speed

        start_time = rospy.Time.now().to_sec()
        while not rospy.is_shutdown() and (rospy.Time.now().to_sec() - start_time) < turn_duration:
            cmd_vel_pub.publish(turn_cmd)
            rate.sleep()

        # Stop rotation after turning
        cmd_vel_pub.publish(stop_cmd)
        rospy.sleep(0.2)

    rospy.loginfo("Square completed.")


if __name__ == '__main__':
    try:
        draw_square()
    except rospy.ROSInterruptException:
        pass