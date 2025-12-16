#!/bin/bash

docker run --rm -it \
  -v "$PWD:/work" \
  -w /work \
  -e GT_ODOM_BAG_FILE="/work/rosbag/gt_200sec.bag" \
  -e ZED_ODOM_BAG_FILE="/work/rosbag/rtabmap_zed_odom90_2025-08-24-14-44-26.bag" \
  -e PG_ODOM_BAG_FILE="/work/rosbag/rtabmap_pg_odom90_2025-08-24-14-12-06.bag" \
  -e OUT_FOLDER="/work/outputs" \
  evo-cli evo.sh