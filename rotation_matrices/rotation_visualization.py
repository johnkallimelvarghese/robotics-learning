"""
This script visualizes the rotation of a frame around the Z-axis using rotation matrices. It defines functions to create rotation matrices for rotations around the X, Y, and Z axes, and a function to plot the frames in 3D space. The main part of the script sets up the world frame and a base frame rotated by 90 degrees around the Z-axis, and then it visualizes both frames using Matplotlib.
The rotation matrices are defined as follows:
- Rotation about the z-axis by an angle θ:
    Rz(θ) = [[cos(θ), -sin(θ), 0],
              [sin(θ), cos(θ), 0],
              [0, 0, 1]]
- Rotation about the x-axis by an angle θ:
    Rx(θ) = [[1, 0, 0],
              [0, cos(θ), -sin(θ)],
              [0, sin(θ), cos(θ)]]
- Rotation about the y-axis by an angle θ:
    Ry(θ) = [[cos(θ), 0, sin(θ)],
              [0, 1, 0],
              [-sin(θ), 0, cos(θ)]]
These matrices can be used to rotate points or vectors in 3D space.
Example usage:
    theta = np.deg2rad(90)  # Convert degrees to radians
    x = np.array([1, 0, 0])  # Point to rotate
    Rz = rotation_matrix_z(theta)  # Get the rotation matrix for z-axis
    rotated_x = Rz @ x  # Rotate the point
"""

import numpy as np
import matplotlib.pyplot as plt

def rotation_matrix_z(theta):

    R=np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R

def rotation_matrix_x(theta):

    R=np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    return R

def rotation_matrix_y(theta):

    R=np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R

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

world_origin = np.array([0, 0, 0])
world_rotation = np.eye(3)  
base_origin = np.array([0,0, 0])
theta = np.deg2rad(90)
base_rotation = rotation_matrix_z(theta)

fig=plt.figure(figsize=(8, 8))
ax=fig.add_subplot(111, projection='3d')

plot_frame(world_origin, world_rotation, 'World Frame', ax)
plot_frame(base_origin, base_rotation, 'Base Frame', ax)
ax.set_xlim([-1.5, 1.5])
ax.set_ylim([-1.5, 1.5])
ax.set_zlim([-1.5, 1.5])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title("Rotation Around Z Axis")
plt.show()
