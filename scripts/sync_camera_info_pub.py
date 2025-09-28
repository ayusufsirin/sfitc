#!/usr/bin/env python
# -*- coding: utf-8 -*-
import copy
import yaml
import rospy
from sensor_msgs.msg import Image, CameraInfo, RegionOfInterest

def dict_to_camerainfo(d):
    ci = CameraInfo()
    # header will be filled from the image later
    ci.height = int(d['height'])
    ci.width  = int(d['width'])
    ci.distortion_model = d['distortion_model']
    ci.D = list(d['D'])
    ci.K = list(d['K'])
    ci.R = list(d['R'])
    ci.P = list(d['P'])
    ci.binning_x = int(d.get('binning_x', 0))
    ci.binning_y = int(d.get('binning_y', 0))

    roi = d.get('roi', {})
    ci.roi = RegionOfInterest()
    ci.roi.x_offset   = int(roi.get('x_offset', 0))
    ci.roi.y_offset   = int(roi.get('y_offset', 0))
    ci.roi.height     = int(roi.get('height', 0))
    ci.roi.width      = int(roi.get('width', 0))
    ci.roi.do_rectify = bool(roi.get('do_rectify', False))
    return ci

class SyncCameraInfoPub(object):
    def __init__(self):
        self.image_topic = rospy.get_param('~image_topic', '/camera/image')
        self.info_topic  = rospy.get_param('~camera_info_topic', '/camera/camera_info')
        self.copy_frame_id = bool(rospy.get_param('~copy_frame_id', True))
        self.frame_id_override = rospy.get_param('~frame_id', None)
        self.force_dims_from_image = bool(rospy.get_param('~force_dims_from_image', True))
        self.warn_on_dim_mismatch = bool(rospy.get_param('~warn_on_dim_mismatch', True))
        self.rate_limit_hz = float(rospy.get_param('~rate_limit_hz', 0.0))  # 0 = no throttle

        # Load CameraInfo template (either inline dict or YAML file path)
        msg_dict = rospy.get_param('~camera_info', None)
        if msg_dict is None:
            cfg_path = rospy.get_param('~camera_info_file', None)
            if not cfg_path:
                rospy.logfatal("Provide ~camera_info (dict) OR ~camera_info_file (path).")
                raise SystemExit(1)
            with open(cfg_path, 'r') as f:
                msg_dict = yaml.safe_load(f)

        self.template = dict_to_camerainfo(msg_dict)
        self.pub = rospy.Publisher(self.info_topic, CameraInfo, queue_size=10, latch=False)
        self.last_pub_time = rospy.Time(0)

        # Subscribe to the image topic
        self.sub = rospy.Subscriber(self.image_topic, Image, self.image_cb, queue_size=10)

        rospy.loginfo("sync_camera_info_pub: listening on %s, publishing %s",
                      self.image_topic, self.info_topic)

    def image_cb(self, img):
        # Optional throttle
        if self.rate_limit_hz > 0.0:
            dt = (img.header.stamp - self.last_pub_time).to_sec()
            if dt < (1.0 / self.rate_limit_hz):
                return

        ci = copy.deepcopy(self.template)

        # Header: match image exactly for perfect sync
        ci.header.stamp = img.header.stamp
        ci.header.seq   = img.header.seq

        if self.frame_id_override:
            ci.header.frame_id = self.frame_id_override
        elif self.copy_frame_id:
            ci.header.frame_id = img.header.frame_id

        # Dimensions: match the image if requested
        if self.force_dims_from_image:
            if (ci.width != img.width or ci.height != img.height) and self.warn_on_dim_mismatch:
                rospy.logwarn_once(
                    "CameraInfo dims (%dx%d) != Image dims (%dx%d); overriding with image dims."
                    % (ci.width, ci.height, img.width, img.height)
                )
            ci.width  = img.width
            ci.height = img.height

        self.pub.publish(ci)
        self.last_pub_time = img.header.stamp

def main():
    rospy.init_node('sync_camera_info_pub', anonymous=False)
    SyncCameraInfoPub()
    rospy.spin()

if __name__ == '__main__':
    main()
