#!/usr/bin/env python3
import math
import random
import rospy
from sensor_msgs.msg import Range
from std_msgs.msg import Float32


def multi_sensor_publisher():
    # Initialize the ROS node with a unique name
    rospy.init_node('multi_sensor_publisher', anonymous=True)

    # Create one dedicated publisher per sensor topic
    temp_pub = rospy.Publisher('/sensors/temperature', Float32, queue_size=10)
    humidity_pub = rospy.Publisher('/sensors/humidity', Float32, queue_size=10)
    distance_pub = rospy.Publisher('/sensors/distance', Range, queue_size=10)

    # Publish all sensor topics at 5 Hz
    rate = rospy.Rate(5)

    step = 0
    rospy.loginfo("Multi-sensor publisher started with separate topics per sensor.")

    while not rospy.is_shutdown():
        now = rospy.Time.now()

        # 1. Synthetic temperature sensor (smooth wave + Gaussian noise)
        temp_msg = Float32()
        temp_val = 24.0 + 2.5 * math.sin(step * 0.15) + random.gauss(0.0, 0.2)
        temp_msg.data = round(temp_val, 2)
        temp_pub.publish(temp_msg)

        # 2. Synthetic humidity sensor (phase-shifted wave + Gaussian noise)
        humidity_msg = Float32()
        humidity_val = 55.0 + 8.0 * math.cos(step * 0.1) + random.gauss(0.0, 0.5)
        humidity_msg.data = round(max(0.0, min(100.0, humidity_val)), 2)
        humidity_pub.publish(humidity_msg)

        # 3. Synthetic ultrasonic/IR distance sensor using sensor_msgs/Range
        distance_msg = Range()
        distance_msg.header.stamp = now
        distance_msg.header.frame_id = 'range_sensor_link'
        distance_msg.radiation_type = Range.ULTRASOUND
        distance_msg.field_of_view = 0.26
        distance_msg.min_range = 0.05
        distance_msg.max_range = 4.00
        dist_val = 1.5 + 0.8 * math.sin(step * 0.25) + random.gauss(0.0, 0.03)
        distance_msg.range = round(max(distance_msg.min_range, min(distance_msg.max_range, dist_val)), 3)
        distance_pub.publish(distance_msg)

        rospy.loginfo(
            "Temp: %.2f C | Humidity: %.2f %% | Distance: %.3f m",
            temp_msg.data,
            humidity_msg.data,
            distance_msg.range,
        )

        step += 1
        rate.sleep()


if __name__ == '__main__':
    try:
        multi_sensor_publisher()
    except rospy.ROSInterruptException:
        pass