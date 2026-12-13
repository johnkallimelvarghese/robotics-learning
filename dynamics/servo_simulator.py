"""
This script simulates a simple servo motor model and visualizes its angle response over time.
The servo motor is modeled as a first-order system with a specified time constant (tau). 
The simulation runs for a specified duration, updating the servo's angle at each time step based on the error between the target angle and the current angle. 
The results are plotted to visualize the servo's angle response
"""
import numpy as np
import matplotlib.pyplot as plt

#simulation Parameters
dt=0.001
simulation_time=3.0
time = np.arange(0, simulation_time, dt)

#servo Parameters
target_angle=90.0  # Target angle in degrees
tau=0.3  # Time constant

#initial angle
angle=0.0
angle_history=[]

for t in time:

    error=target_angle-angle
    dangle_dt=error/tau
    angle += dangle_dt * dt
    angle_history.append(angle)

# Plot the results
plt.figure(figsize=(12, 5))
plt.plot(time, angle_history, label="Servo Angle")
plt.axhline(y=target_angle, color='r', linestyle='--', label="Target Angle")
plt.title("Servo Angle Response")
plt.xlabel("Time (s)")
plt.ylabel("Angle (degrees)")
plt.legend()
plt.grid(True)
plt.show()