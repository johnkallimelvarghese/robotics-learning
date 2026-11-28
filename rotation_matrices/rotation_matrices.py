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
