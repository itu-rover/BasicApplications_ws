#!/usr/bin/env python3
import rospy
from std_msgs.msg import String


def callback(msg):
    # Log the received message data to the console
    rospy.loginfo("I heard: %s", msg.data)


def listener():
    # Initialize the node with the name 'listener'
    # anonymous=True appends a random number to avoid name collisions if multiple instances run
    rospy.init_node('listener', anonymous=True)

    # Subscribe to the '\chatter' topic with String message type and register the callback
    rospy.Subscriber('\chatter', String, callback)

    # Keep the node running and wait for incoming messages until shutdown
    rospy.spin()


if __name__ == '__main__':
    try:
        listener()
    except rospy.ROSInterruptException:
        pass