#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import PointCloud

def point_cloud_callback(msg):
    # This function is called every time a new PointCloud message is received
    
    # Check if there are points and channels
    if not msg.points or not msg.channels:
        rospy.loginfo("Received an empty PointCloud message.")
        return

    # Assuming the first channel is "intensity"
    intensities = msg.channels[0].values
    
    rospy.loginfo("Received a PointCloud message.")
    
    # Iterate through each point and its corresponding intensity
    for i, point in enumerate(msg.points):
        rospy.loginfo("Point %d: (x=%.2f, y=%.2f, z=%.2f), Intensity=%.2f",
                      i, point.x, point.y, point.z, intensities[i])

def subscribe_point_cloud():
    rospy.init_node('point_cloud_subscriber', anonymous=True)
    
    # Subscribe to the topic with the PointCloud message type
    rospy.Subscriber('my_point_cloud', PointCloud, point_cloud_callback)
    
    rospy.loginfo("PointCloud subscriber started. Waiting for messages on '/my_point_cloud'...")
    rospy.spin()

if __name__ == '__main__':
    try:
        subscribe_point_cloud()
    except rospy.ROSInterruptException:
        pass