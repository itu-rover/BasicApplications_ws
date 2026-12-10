#!/usr/bin/env python3
import rospy
from std_msgs.msg import String


def talker():
    # Initialize the node with the name 'talker' 
    # There can't be multiple nodes with the same name, because anonymous=True
    # Attention when writing parallelized nodes with the same name.
    rospy.init_node('talker', anonymous=True)
    
    # Create a publisher on the '\chatter' topic with a queue size of 10
    pub = rospy.Publisher('\chatter', String, queue_size=10)
    
    # Set the loop rate to 2 Hz (2 messages per second)
    rate = rospy.Rate(2)
    count = 0

    # Keep running until the node is shut down
    while not rospy.is_shutdown():
        # Prepare the string message
        hello_str = f"Hello ROS 1! Count: {count}"
        
        # Log the message and publish it to the topic
        rospy.loginfo(hello_str)
        pub.publish(hello_str)
        
        count += 1
        # Sleep to maintain the desired loop rate
        rate.sleep()

# Run the talker function if this script is executed directly
if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass