"""

This script demonstrates how to transform multiple points using a transformation matrix.
It defines a function to create a rotation matrix for rotation around the Z-axis and constructs a homogeneous transformation matrix that combines rotation and translation. The script then applies this transformation to a set of points in 3D space and prints the transformed points.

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

points = np.array([
    [1,0,0],
    [0,1,0],
    [1,1,1]])

points_homogeneous = np.hstack((points, np.ones((3, 1))))
transformed_points = (T @ points_homogeneous.T).T#1st transformation for multiplication of points, 2nd/oustide multiplication transformation for to get back the original structure of the points array
print("Transformed Points:\n", transformed_points)
    