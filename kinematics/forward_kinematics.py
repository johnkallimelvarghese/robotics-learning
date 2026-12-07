"""
This script implements forward kinematics for a 2-link robotic arm.
It defines functions to compute the positions of the base, joint 1, and the end effector based on the given joint angles and link lengths. 
The script also provides a function to visualize the robotic arm in 2D space using Matplotlib. 
Additionally, it calculates and visualizes the workspace of the robotic arm, both with and without joint limits.
"""

import numpy as np
import matplotlib.pyplot as plt

L1=10
L2=8

def forward_kinematics(theta1, theta2):

    theta1_rad=np.radians(theta1)
    theta2_rad=np.radians(theta2)

    x1=L1*np.cos(theta1_rad)
    y1=L1*np.sin(theta1_rad)
    x2=x1+L2*np.cos(theta1_rad+theta2_rad)
    y2=y1+L2*np.sin(theta1_rad+theta2_rad)
    return (0,0),(x1, y1), (x2, y2)

def forward_kinematics_display(theta1, theta2):

    theta1_rad=np.radians(theta1)
    theta2_rad=np.radians(theta2)

    x1=L1*np.cos(theta1_rad)
    y1=L1*np.sin(theta1_rad)
    x2=x1+L2*np.cos(theta1_rad+theta2_rad)
    y2=y1+L2*np.sin(theta1_rad+theta2_rad)
    x1_rounded = round(x1, 2)
    y1_rounded = round(y1, 2)
    x2_rounded = round(x2, 2)
    y2_rounded = round(y2, 2)
    return (0,0), (x1_rounded, y1_rounded), (x2_rounded, y2_rounded)
b, j1, end_eff= forward_kinematics_display(30, 45)

print("Base:", b)
print("Joint 1:", j1)
print("End Effector:", end_eff)

def plot_robot(theta1, theta2):

    base, joint1, end_effector = forward_kinematics(theta1, theta2)
    x=[base[0], joint1[0], end_effector[0]]
    y=[base[1], joint1[1], end_effector[1]]

    plt.figure(figsize=(8,8))

    plt.plot(x,y, 'o-', linewidth=4, markersize=9)

    plt.scatter(end_effector[0], end_effector[1], color='red', s=100, label='End Effector', zorder=5)
    plt.axhline(0, color='gray', linewidth=5)
    plt.axvline(0, color='gray', linewidth=5)
    #plt.xlim(-20, 20)
    # plt.ylim(-20, 20)
    plt.title(f"2-Link Robot | θ1={theta1}°, θ2={theta2}°")
    plt.axis('equal')
    plt.grid(True)
    plt.legend()

    plt.show()

plot_robot(-45, 90)

def calculate_workspace(theta1_range, theta2_range):
    theta1_values = np.linspace(theta1_range[0], theta1_range[1], 150)
    theta2_values = np.linspace(theta2_range[0], theta2_range[1], 150)

    T1,T2 = np.meshgrid(theta1_values, theta2_values)

    T1_rad = np.radians(T1)
    T2_rad = np.radians(T2)

    X=L1*np.cos(T1_rad) + L2*np.cos(T1_rad + T2_rad)
    Y=L1*np.sin(T1_rad) + L2*np.sin(T1_rad + T2_rad)

    return X.flatten(), Y.flatten()

X_limited,Y_limited = calculate_workspace((-180,180), (-135, 135))
X,Y = calculate_workspace((-180, 180), (-180, 180))

plt.figure(figsize=(13, 6))

# Full workspace
plt.subplot(1, 2, 1)
plt.scatter(X, Y, s=1)
plt.title("Without Joint Limits")
plt.xlabel("X (cm)")
plt.ylabel("Y (cm)")
plt.axis("equal")
plt.grid(True)

# Restricted workspace
plt.subplot(1, 2, 2)
plt.scatter(X_limited, Y_limited, s=1)
plt.title("With Joint Limits")
plt.xlabel("X (cm)")
plt.ylabel("Y (cm)")
plt.axis("equal")
plt.grid(True)

plt.tight_layout()
plt.show()

