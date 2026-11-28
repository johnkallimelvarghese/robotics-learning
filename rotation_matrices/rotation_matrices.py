"""
This module contains functions to generate rotation matrices for 3D rotations about the x, y, and z axes.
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

theta=np.deg2rad(90)
x=np.array([1, 0, 0])
Rz=rotation_matrix_z(theta)
print(Rz)
#P'=R @ P
rotated_x=Rz @ x
print(rotated_x)
