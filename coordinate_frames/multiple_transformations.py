"""
This script demonstrates the composition of multiple transformations in a robotic context. 
Can be considered as an robotic arm with multiple joints, where each joint has its own transformation relative to the previous joint.
"""
import numpy as np

def create_transform(R,p):
    T=np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = p
    return T

T_WB=create_transform(np.eye(3),np.array([1,0,0]))
T_B1=create_transform(np.eye(3),np.array([2,0,0]))
T_12=create_transform(np.eye(3),np.array([0,3,0]))
T_2E=create_transform(np.eye(3),np.array([0,0,2]))

T_WE=T_WB @ T_B1 @ T_12 @ T_2E
print("Combined Transformation Matrix:\n", T_WE)
position=T_WE[:3, 3]
print("End-Effector Position in World Frame:\n", position)