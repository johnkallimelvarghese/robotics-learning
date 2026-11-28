"""
This script demonstrates the composition of rotation matrices in 3D space.
It defines functions to create rotation matrices for rotations around the X, Y, and Z axes.
The script then computes the result of applying two rotations in different orders and prints the resulting rotation matrices.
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
              [-sin(θ), 0, cos(θ)]]"""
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

Rz= rotation_matrix_z(np.deg2rad(90))  # Get the rotation matrix for z-axis
Rx= rotation_matrix_x(np.deg2rad(90))  # Get the rotation matrix for x-axis

R1= Rz @ Rx  # First rotate about z-axis, then about x-axis
R2= Rx @ Rz  # First rotate about x-axis, then about z-axis 

print("z then x rotation:\n", R1)

print("x then z rotation:\n", R2)
