"""
This script visualizes homogeneous transformations in 3D space using Matplotlib. It defines a function to plot coordinate frames and demonstrates the transformation of a point from one frame to another.
The script sets up a world frame and a robot base frame, applies a homogeneous transformation to the robot base frame, and visualizes both frames in 3D space.
The homogeneous transformation matrix combines rotation and translation, allowing for the transformation of points between different coordinate frames.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_frame(origin, rotation, label, ax):

    colors = ['r', 'g', 'b']
    labels = ['X', 'Y', 'Z']
    axis=rotation

    for i in range(3):
        direction = axis[:, i]
        ax.quiver(
            origin[0], origin[1], origin[2],
            direction[0], direction[1], direction[2],
            length=1,
            color=colors[i],
            normalize=True,
        )
        ax.text(
            origin[0] + direction[0],
            origin[1] + direction[1],
            origin[2] + direction[2],
            labels[i],
        )       

    ax.text(*origin,label)

def rotation_matrix_z(theta):

    R=np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R

R= rotation_matrix_z(np.deg2rad(90))  # Get the rotation matrix for z-axis
P=np.array([2,3,1])
T=np.eye(4)
T[:3, :3] = R
T[:3, 3] = P

world_origin = np.array([0, 0, 0])
world_rotation = np.eye(3)

base_origin = P
base_rotation = R

fig = plt.figure(figsize=(9, 8))
ax = fig.add_subplot(111, projection='3d')

plot_frame(
    world_origin,
    world_rotation,
    "World",
    ax
)

plot_frame(
    base_origin,
    base_rotation,
    "Robot Base",
    ax
)

ax.set_xlim(-1, 5)
ax.set_ylim(-1, 5)
ax.set_zlim(-1, 4)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("Homogeneous Transformation Visualization")

plt.show()