#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import PointCloud, ChannelFloat32
from geometry_msgs.msg import Point32
import std_msgs.msg

def publish_point_cloud():
    rospy.init_node('point_cloud_publisher', anonymous=True)
    pub = rospy.Publisher('my_point_cloud', PointCloud, queue_size=10)
    rate = rospy.Rate(1)  # 1 Hz

    while not rospy.is_shutdown():
        # Create a new PointCloud message
        pc_msg = PointCloud()
        
        # Set the header
        pc_msg.header = std_msgs.msg.Header()
        pc_msg.header.stamp = rospy.Time.now()
        pc_msg.header.frame_id = "map"

        # Create points
        point1 = Point32()
        point1.x, point1.y, point1.z = 1.0, 2.0, 3.0
        
        point2 = Point32()
        point2.x, point2.y, point2.z = 4.0, 5.0, 6.0
        
        # Add points to the message
        pc_msg.points.append(point1)
        pc_msg.points.append(point2)
        
        # Create a channel for intensity values
        intensity_channel = ChannelFloat32()
        intensity_channel.name = "intensity"
        intensity_channel.values = [100.0, 200.0]  # One value for each point
        
        # Add the channel to the message
        pc_msg.channels.append(intensity_channel)
        
        rospy.loginfo("Publishing a PointCloud with %d points.", len(pc_msg.points))
        pub.publish(pc_msg)
        
        rate.sleep()

if __name__ == '__main__':
    try:
        publish_point_cloud()
    except rospy.ROSInterruptException:
        pass