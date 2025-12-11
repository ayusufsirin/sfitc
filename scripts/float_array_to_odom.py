#!/usr/bin/env python3
import math
import rospy
from std_msgs.msg import Float32MultiArray
from nav_msgs.msg import Odometry
import tf
import tf2_ros
from geometry_msgs.msg import TransformStamped

class FloatArrayToOdom:
    def __init__(self):
        # Params
        self.frame_id       = rospy.get_param("~frame_id", "odom")
        self.child_frame_id = rospy.get_param("~child_frame_id", "base_link")
        self.yaw_is_degrees = rospy.get_param("~yaw_is_degrees", False)
        self.invert_yaw     = rospy.get_param("~invert_yaw_sign", False)
        self.publish_tf     = rospy.get_param("~publish_tf", True)
        self.twist_in_base_link = rospy.get_param("~twist_in_base_link", True)

        # Publishers
        self.odom_pub = rospy.Publisher("odom", Odometry, queue_size=10)

        # Optional TF broadcaster
        self.br = tf2_ros.TransformBroadcaster() if self.publish_tf else None

        # Subscriber
        rospy.Subscriber("/car_pose_estimate", Float32MultiArray, self.cb, queue_size=10)

        # For quaternion conversion
        self.tf_listener = tf.TransformListener()

        rospy.loginfo("[float_array_to_odom] Ready. Subscribing to /car_pose_estimate and publishing /odom")

    def cb(self, msg: Float32MultiArray):
        data = msg.data
        if len(data) < 7:
            rospy.logwarn_throttle(5.0, "Incoming array has < 7 elements. Got %d", len(data))
            return

        x, y, z = float(data[0]), float(data[1]), float(data[2])
        yaw     = float(data[3])
        speed   = float(data[4])
        # acceleration = float(data[5])  # not used in Odometry
        # driven_distance = float(data[6])

        if self.yaw_is_degrees:
            yaw = math.radians(yaw)
        if self.invert_yaw:
            yaw = -yaw

        # Normalize yaw to [-pi, pi]
        yaw = math.atan2(math.sin(yaw), math.cos(yaw))

        # Quaternion from yaw
        qx, qy, qz, qw = tf.transformations.quaternion_from_euler(0.0, 0.0, yaw)

        # Build Odometry
        odom = Odometry()
        odom.header.stamp = rospy.Time.now()
        odom.header.frame_id = self.frame_id
        odom.child_frame_id  = self.child_frame_id

        odom.pose.pose.position.x = x
        odom.pose.pose.position.y = y
        odom.pose.pose.position.z = z
        odom.pose.pose.orientation.x = qx
        odom.pose.pose.orientation.y = qy
        odom.pose.pose.orientation.z = qz
        odom.pose.pose.orientation.w = qw

        # Unknown covariances (set your own if available)
        # Pose covariance: diagonal -1
        odom.pose.covariance = [
            -1, 0, 0, 0, 0, 0,
             0,-1, 0, 0, 0, 0,
             0, 0,-1, 0, 0, 0,
             0, 0, 0,-1, 0, 0,
             0, 0, 0, 0,-1, 0,
             0, 0, 0, 0, 0,-1
        ]
        # Twist covariance: diagonal -1
        odom.twist.covariance = list(odom.pose.covariance)

        # Fill twist
        if self.twist_in_base_link:
            # robot-frame forward speed
            odom.twist.twist.linear.x = speed
            odom.twist.twist.linear.y = 0.0
        else:
            # world-frame projection (vx, vy in odom)
            odom.twist.twist.linear.x = speed * math.cos(yaw)
            odom.twist.twist.linear.y = speed * math.sin(yaw)

        odom.twist.twist.linear.z = 0.0
        odom.twist.twist.angular.z = 0.0  # no angular rate provided; set if you have it

        # Publish odom
        self.odom_pub.publish(odom)

        # Publish TF (odom -> base_link)
        if self.br is not None:
            t = TransformStamped()
            t.header.stamp = odom.header.stamp
            t.header.frame_id = self.frame_id
            t.child_frame_id  = self.child_frame_id
            t.transform.translation.x = x
            t.transform.translation.y = y
            t.transform.translation.z = z
            t.transform.rotation.x = qx
            t.transform.rotation.y = qy
            t.transform.rotation.z = qz
            t.transform.rotation.w = qw
            self.br.sendTransform(t)

def main():
    rospy.init_node("float_array_to_odom", anonymous=False)
    FloatArrayToOdom()
    rospy.spin()

if __name__ == "__main__":
    main()
