"""
This script simulates a DC motor with an encoder and visualizes the actual angular position and speed of the motor compared to the measurements from the encoder.
The simulation models the electrical and mechanical dynamics of the motor, including the effects of supply voltage, resistance, inductance, torque constant, back EMF constant, inertia, and damping. 
The encoder is modeled to provide position and speed measurements based on the actual angular position of the motor, with a specified counts per revolution (CPR).
The results are plotted to show the actual motor position and speed compared to the encoder measurements, and the final results are printed for reference.
"""

import numpy as np
import matplotlib.pyplot as plt

V = 12.0
R = 2.0
L = 0.5
Kt = 0.1
Ke = 0.1
J = 0.02
b = 0.02

CPR=400#counts per revolution

dt = 0.001
simulation_time = 5.0
time = np.arange(0, simulation_time, dt)

current = 0.0
omega = 0.0
theta = 0.0

actual_position=[]
encoder_position=[]

actual_rpm=[]
encoder_rpm=[]

encoder_counts=[]
previous_count=0

# 6. Simulate motor and encoder
for t in time:

    # Apply constant motor voltage
    voltage = V

    # Motor electrical dynamics
    di_dt = (voltage - R * current - Ke * omega) / L

    # Motor mechanical dynamics
    domega_dt = (Kt * current - b * omega) / J

    # Euler integration
    current += di_dt * dt
    omega += domega_dt * dt

    # Integrate angular position
    theta += omega * dt

    # Actual angular position in degrees
    actual_deg = np.degrees(theta)

    # Actual motor speed in RPM
    rpm = omega * 60 / (2 * np.pi)

    # Generate encoder count
    count = int(np.floor(theta / (2 * np.pi) * CPR))

    # Convert encoder count to angular position
    measured_deg = count / CPR * 360

    # Estimate RPM using encoder count difference
    delta_count = count - previous_count

    measured_rpm = (
        delta_count / CPR
    ) * (60 / dt)

    # Store measurements
    actual_position.append(actual_deg)
    encoder_position.append(measured_deg)

    actual_rpm.append(rpm)
    encoder_rpm.append(measured_rpm)

    encoder_counts.append(count)

    previous_count = count


# 7. Plot angular position
plt.figure(figsize=(10, 5))

plt.plot(time, actual_position, label="Actual position")
plt.plot(time, encoder_position, "--",
         label="Encoder position")

plt.xlabel("Time (seconds)")
plt.ylabel("Angular position (degrees)")
plt.title("Motor Position vs Encoder Measurement")
plt.legend()
plt.grid()
plt.show()


# 8. Plot rotational speed
plt.figure(figsize=(10, 5))

plt.plot(time, actual_rpm, label="Actual RPM")
plt.plot(time, encoder_rpm, alpha=0.7,
         label="Encoder RPM")

plt.xlabel("Time (seconds)")
plt.ylabel("Speed (RPM)")
plt.title("Actual Speed vs Encoder Speed")
plt.legend()
plt.grid()
plt.show()


# 9. Print final results
print("\nENCODER SIMULATION RESULTS")

print("Final encoder count:", encoder_counts[-1])

print(
    "Measured angular position:",
    round(encoder_position[-1], 2), "degrees"
)

print(
    "Actual angular position:",
    round(actual_position[-1], 2), "degrees"
)

print(
    "Actual motor speed:",
    round(actual_rpm[-1], 2), "RPM"
)
