# ROS2 Reactive Obstacle Avoidance

A Gazebo mobile-robot project with a LiDAR-driven ROS 2 obstacle-avoidance node. The rover drives forward when clear, turns toward the more open side when blocked, and reverses when all three sampled directions are too close.

Completed as part of [WinteROS 2025](https://gymkhana.iitb.ac.in/instiapp/event/winteros-bootcamp--electronics-and-robotics-club-c538d1c6), a ROS bootcamp conducted by the Electronics and Robotics Club (ERC), IIT Bombay. Package and asset provenance is documented in [Attribution](docs/ATTRIBUTION.md).

![Iron Rover beside an obstacle in its Gazebo world](docs/evidence/iron-rover-gazebo.png)

This screenshot was captured from the project running in Gazebo. During that run, `tonystarklogic` logged an obstacle detection and a left turn. A still frame shows the robot and world; the motion decision is observable in the node log.

## Included packages

- `src/assgn`: Iron Rover URDF, IronManCave world, Gazebo bridge, RViz settings, and `tonystarklogic` obstacle-avoidance node.

This is a standalone ROS workspace. Keep it separate from the other project repositories because some of them use different packages with related robot models.

## Requirements and build

Ubuntu 24.04 with [ROS 2 Jazzy](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html), [Gazebo Harmonic](https://gazebosim.org/docs/harmonic/install_ubuntu/), and a graphical display. From this repository root:

```bash
bash scripts/bootstrap_ubuntu.sh
source scripts/env.sh
```

The bootstrap script installs ROS–Gazebo dependencies, resolves package dependencies with `rosdep`, and runs `colcon build --symlink-install`. Source `scripts/env.sh` in each new terminal.

## Run

Terminal 1:

```bash
source scripts/env.sh
ros2 launch assgn Assgn.launch.py rviz:=false
```

Once Gazebo has spawned `IronRover_M1`, Terminal 2:

```bash
source scripts/env.sh
ros2 run assgn tonystarklogic
```

The node subscribes to `/scan` and publishes `/cmd_vel`. Stop Terminal 2 before Terminal 1. The obstacle-avoidance rules are in `src/assgn/assgn/tonystarklogic.py`; they are a reactive controller, not a global path planner.

## Evidence and provenance

- [Gazebo screenshot](docs/evidence/iron-rover-gazebo.png), captured from a live run.
- [Source notes](docs/ATTRIBUTION.md).

