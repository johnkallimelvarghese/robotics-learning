"""
This module provides functions for homogeneous transformations in 3D space.
A homogeneous transformation combines rotation and translation into a single 4x4 matrix, allowing for the transformation of points and vectors in 3D space.
The homogeneous transformation matrix is defined as follows:
    T = [[R, P],
         [0, 1]]
Where R is a 3x3 rotation matrix, P is a 3x1 translation vector, and the last row is [0, 0, 0, 1].
Example usage:
    theta = np.deg2rad(90)  # Convert degrees to radians
    R = rotation_matrix_z(theta)  # Get the rotation matrix for z-axis
    P = np.array([2, 3, 1])  # Translation vector
    T = np.eye(4)  # Create a 4x4 identity matrix
    T[:3, :3] = R  # Set the rotation part
    T[:3, 3] = P  # Set the translation part
    HP = np.array([1, 0, 0, 1])  # Homogeneous point
    transformed_HP = T @ HP  # Apply the transformation
"""

import numpy as np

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
print("Transformation Matrix:\n", T)

HP=np.array([1, 0, 0, 1])  # Homogeneous point
transformed_HP=T @ HP  # Apply the transformation
print("Transformed Homogeneous Point:\n", transformed_HP)