"""
This script visualizes a 2-link robotic arm in 3D space using forward kinematics. 
It defines functions to create rotation matrices, translation matrices, and homogeneous transformation matrices. 
The forward kinematics function computes the transformations from the base to each joint and the end-effector. 
The script then visualizes the robot's links and coordinate frames in 3D space using Matplotlib. 
The user can specify the joint angles in degrees, and the script will display the robot's configuration along with the end-effector position.
"""

import numpy as np
import matplotlib.pyplot as plt

def rotation_z(theta):
    C = np.cos(theta)
    S = np.sin(theta)
    return np.array([[C, -S, 0],
                  [S, C, 0],
                  [0, 0, 1]])

def translation_x(distance):
    T=np.eye(4)
    T[0,3]=distance
    return T

def create_transform(R, p):
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = p
    return T

def forward_kinematics(q1,q2,L1,L2):

    #joint 1 to link 1
    T01=create_transform(rotation_z(q1),np.array([0,0,0]))@translation_x(L1)

    #joint 2 to link 2
    T12=create_transform(rotation_z(q2),np.array([0,0,0]))@translation_x(L2)

    T02=T01@T12
    return T01, T12, T02

def plot_frame(ax, origin, R, label, length=0.5):

    colors = ['r', 'g', 'b']
    axes_labels = ['X', 'Y', 'Z']

    for i in range(3):

        direction = R[:, i] * length

        ax.quiver(
            *origin,
            *direction,
            color=colors[i],
            arrow_length_ratio=0.2
        )

        endpoint = origin + direction

        ax.text(
            *endpoint,
            f'{label}-{axes_labels[i]}'
        )

def plot_robot(q1_deg, q2_deg):

    L1 = 3
    L2 = 2

    q1 = np.deg2rad(q1_deg)
    q2 = np.deg2rad(q2_deg)

    T01, T12, T02 = forward_kinematics(
        q1, q2, L1, L2
    )

    # Extract joint positions
    P0 = np.array([0, 0, 0])
    P1 = T01[:3, 3]
    P2 = T02[:3, 3]

    # Extract orientations
    R0 = np.eye(3)
    R1 = T01[:3, :3]
    R2 = T02[:3, :3]

    # Create figure
    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection='3d')

    # Plot robot links
    ax.plot(
        [P0[0], P1[0]],
        [P0[1], P1[1]],
        [P0[2], P1[2]],
        linewidth=5,
        marker='o'
    )

    ax.plot(
        [P1[0], P2[0]],
        [P1[1], P2[1]],
        [P1[2], P2[2]],
        linewidth=5,
        marker='o'
    )

    # Plot coordinate frames
    plot_frame(ax, P0, R0, "Base")
    plot_frame(ax, P1, R1, "Joint 1")
    plot_frame(ax, P2, R2, "End")

    # Display end-effector position
    print("End-effector position:", P2)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    ax.set_title(
        f"2-Link Robot | q1={q1_deg}°, q2={q2_deg}°"
    )

    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_zlim(-2, 2)

    ax.set_box_aspect([1, 1, 0.5])

    plt.show()


plot_robot(30, 45)