#!/usr/bin/env python3
import math
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class ReactiveObstacleAvoidance:
    def __init__(self):
        # Initialize the ROS node
        rospy.init_node('turtlebot_obstacle_avoidance', anonymous=True)

        # Subscribe to /scan and publish velocity commands to /cmd_vel
        self.scan_sub = rospy.Subscriber('/scan', LaserScan, self.scan_callback, queue_size=1)
        self.cmd_vel_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

        # Motion and obstacle avoidance parameters
        self.max_linear_speed = 0.25      # Max forward speed when path is clear (m/s)
        self.min_linear_speed = 0.04      # Min forward speed to avoid spinning in place (m/s)
        self.max_angular_speed = 1.35     # Max turning speed when obstacle is at critical distance (rad/s)

        self.detect_distance = 1.85       # Start steering smoothly at this distance (m)
        self.critical_distance = 0.55     # Full distance-proportional turning intensity reached here (m)
        self.smoothing_alpha = 0.22       # Low-pass filter weight for smooth commands

        # Sector angle windows in degrees relative to robot forward (+X = 0 deg, +Y/Left = +90 deg)
        self.front_half_angle = math.radians(35.0)
        self.left_min_angle = math.radians(35.0)
        self.left_max_angle = math.radians(110.0)
        self.right_min_angle = math.radians(-110.0)
        self.right_max_angle = math.radians(-35.0)

        self.current_linear = 0.08
        self.current_angular = 0.0

        self.right_dist = self.detect_distance
        self.front_dist = self.detect_distance
        self.left_dist = self.detect_distance
        self.has_scan = False

    def _normalize_angle(self, angle):
        # Wrap angle into [-pi, pi]
        return math.atan2(math.sin(angle), math.cos(angle))

    def _angle_in_range(self, angle, low, high):
        # Check if normalized angle lies within [low, high]
        return low <= angle <= high

    def _clean_sector(self, values, range_min, range_max):
        upper = min(range_max if math.isfinite(range_max) else 5.0, 5.0)
        lower = max(range_min if math.isfinite(range_min) else 0.05, 0.05)

        valid = []
        for r in values:
            if math.isfinite(r):
                valid.append(max(lower, min(upper, r)))

        if not valid:
            return upper

        # 10th percentile reacts quickly to nearby obstacles while filtering single-ray glitches
        valid.sort()
        idx = int(0.10 * (len(valid) - 1))
        return valid[idx]

    def scan_callback(self, scan_msg):
        n = len(scan_msg.ranges)
        if n == 0 or scan_msg.angle_increment == 0.0:
            return

        front_vals = []
        left_vals = []
        right_vals = []

        for i, r in enumerate(scan_msg.ranges):
            raw_angle = scan_msg.angle_min + i * scan_msg.angle_increment
            angle = self._normalize_angle(raw_angle)

            if self._angle_in_range(angle, -self.front_half_angle, self.front_half_angle):
                front_vals.append(r)
            elif self._angle_in_range(angle, self.left_min_angle, self.left_max_angle):
                left_vals.append(r)
            elif self._angle_in_range(angle, self.right_min_angle, self.right_max_angle):
                right_vals.append(r)

        self.front_dist = self._clean_sector(front_vals, scan_msg.range_min, scan_msg.range_max)
        self.left_dist = self._clean_sector(left_vals, scan_msg.range_min, scan_msg.range_max)
        self.right_dist = self._clean_sector(right_vals, scan_msg.range_min, scan_msg.range_max)
        self.has_scan = True

    def compute_velocity(self):
        span = max(self.detect_distance - self.critical_distance, 1e-3)

        # 1. Scale forward speed with front clearance
        if self.front_dist >= self.detect_distance:
            clear_ratio = 1.0
            distance_factor = 0.0
        elif self.front_dist <= self.critical_distance:
            clear_ratio = 0.0
            distance_factor = 1.0
        else:
            clear_ratio = (self.front_dist - self.critical_distance) / span
            # Directly proportional to proximity: closer obstacle -> higher distance_factor (0.0 to 1.0)
            distance_factor = 1.0 - clear_ratio

        target_linear = self.min_linear_speed + clear_ratio * (
            self.max_linear_speed - self.min_linear_speed
        )

        # 2. Distance-proportional angular velocity toward the clearer side
        clearance_diff = self.left_dist - self.right_dist

        if distance_factor > 0.0:
            if abs(clearance_diff) > 0.05:
                direction = 1.0 if clearance_diff > 0.0 else -1.0
                # Proportional gain from side clearance difference (clamped to [0.25, 1.0])
                clearance_gain = max(0.25, min(1.0, abs(clearance_diff) / 0.8))
            else:
                # Nearly symmetric clearance: steer consistently left
                direction = 1.0
                clearance_gain = 0.5

            # Angular speed scales directly with obstacle proximity (distance_factor)
            target_angular = direction * distance_factor * clearance_gain * self.max_angular_speed
        else:
            # Gentle centering adjustment when no obstacle is within detect_distance
            target_angular = max(
                -0.20 * self.max_angular_speed,
                min(0.20 * self.max_angular_speed, clearance_diff * 0.35),
            )

        # 3. Smooth velocity transitions to avoid sudden jumps
        self.current_linear = (
            self.smoothing_alpha * target_linear
            + (1.0 - self.smoothing_alpha) * self.current_linear
        )
        self.current_angular = (
            self.smoothing_alpha * target_angular
            + (1.0 - self.smoothing_alpha) * self.current_angular
        )

        cmd = Twist()
        cmd.linear.x = max(self.min_linear_speed, self.current_linear)
        cmd.angular.z = self.current_angular
        return cmd

    def run(self):
        rate = rospy.Rate(20)

        rospy.loginfo("Distance-proportional reactive obstacle avoidance started.")

        while not rospy.is_shutdown():
            if self.has_scan:
                cmd = self.compute_velocity()
                self.cmd_vel_pub.publish(cmd)
            rate.sleep()


if __name__ == '__main__':
    try:
        node = ReactiveObstacleAvoidance()
        node.run()
    except rospy.ROSInterruptException:
        pass