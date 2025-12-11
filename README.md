# Sensor Fusion in the Cloud

> **🛈:** Move under the Catkin workspace which includes this repo is cloned under its `src` directory.

# Build

```bash
catkin_make
```

# Citrus Farm Dataset

```bash
source /opt/ros/noetic/setup.bash
source devel/setup.bash
roslaunch sfitc citrus_farm.launch
roslaunch sfitc odom90.launch
```

```bash
rosparam set use_sim_time true
rosbag play -s 0 -u 400 -r 0.5 --clock \
~/Development/DS/Citrus-Farm-Dataset/01_13B_Jackal/base_*.bag \
~/Development/DS/Citrus-Farm-Dataset/01_13B_Jackal/zed_*.bag \
~/Development/DS/Citrus-Farm-Dataset/01_13B_Jackal/odom_*.bag \
~/Development/DS/Citrus-Farm-Dataset/01_13B_Jackal/gt.bag
```

# Sensor Suite V2

```bash
source devel/setup.bash
roslaunch sfitc sensor_suite_v2.launch
```

```bash
rosparam set use_sim_time true
rosbag play -r 0.5 --clock ~/Development/DS/SensorSuiteV2/test10.bag
```

```bash
rosparam set use_sim_time true
rosbag play -r 0.5 --clock ~/Development/DS/SensorSuiteV2/test7\(draw8\).bag
```

```bash
rosparam set use_sim_time true
rosbag play -r 0.5 --clock ~/Development/DS/SensorSuiteV2/test2.bag
```

```bash
rosparam set use_sim_time true
rosbag play -r 0.5 --clock ~/Development/DS/SensorSuiteV2/METU/deney10.bag
```

# DTU Autonomous Roadrunners

```bash
rosbag play --clock 14229995/03-2020\ RRC/2020-03-11-15-39.bag
```