"""

This script demonstrates the composition of transformations in 3D space using homogeneous transformation matrices.
It defines functions to create rotation matrices for rotations around the Z-axis and constructs homogeneous transformation matrices that combine rotation and translation. 
The script then computes the result of applying two transformations in sequence and prints the resulting transformation matrix and the position of the end-effector in the world frame. 
It also demonstrates how to compute the inverse of a transformation matrix and apply it to transform a point from one frame to another.

"""

import numpy as np

def create_transform(R,p):
    T=np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = p
    return T

def rotation_matrix_z(theta):
    R=np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R
theta=np.deg2rad(90)

#Base transformation 
R_WB= rotation_matrix_z(theta) 
P_WB=np.array([2,0,0])
T_WB=create_transform(R_WB,P_WB)

#end-effector transformation
R_BE=np.eye(3)
P_BE=np.array([1,0,0])
T_BE=create_transform(R_BE,P_BE)

#Combined transformation
T_WE=T_WB @ T_BE
print("Combined Transformation Matrix:\n", T_WE)
position=T_WE[:3, 3]
print("End-Effector Position in World Frame:\n", position)

def inverse_transform(T):
    R=T[:3, :3]
    P=T[:3, 3]
    T_inv=np.eye(4)
    T_inv[:3, :3]=R.T
    T_inv[:3, 3]=-R.T @ P
    return T_inv
T_BW=inverse_transform(T_WB)
print("Inverse Transformation Matrix:\n", T_BW)
P_W=np.array([2,1,0,1])
P_B=T_BW @ P_W
print("Point in Base Frame:\n", P_B)

# Verify inverse transformation
I = T_WB @ T_BW

print("Identity check:\n", I)