# SFITC ROS 1 — Thesis Archive

> [!IMPORTANT]
> This repository is the archived ROS 1 SFITC package used for the master's
> thesis experiments. It is preserved for reproducibility and is no longer
> maintained. Active development continues in
> [sfitc-ros2](https://github.com/ayusufsirin/sfitc-ros2).

SFITC combines two thesis-era components:

- `scripts/lu.py`: odometry-assisted temporal LiDAR accumulation.
- `scripts/pg.py`: GPU-accelerated Papoulis-Gerchberg stereo-camera and LiDAR
  depth fusion.

Launch and configuration files cover Citrus Farm and SensorSuiteV2 inputs,
camera-info synchronization, TF publication, RTAB-Map, and RViz.

The final working algorithm state is tagged `thesis-code-final-2026`. The
historical precursor repositories are `lidar_upsample` and
`CitrusFarmSFITC`.

## Environment

- Ubuntu 20.04
- ROS Noetic / Catkin
- Python 3.8
- CuPy, NumPy, OpenCV, and RTAB-Map

This package is pinned from the archived `master_thesis` repository at the
exact commit used for its final archival state.

## License

BSD, matching the original ROS package manifest.
