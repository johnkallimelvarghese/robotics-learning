"""
This script simulates the dynamics of a DC motor using Euler integration.
It models the electrical and mechanical dynamics of the motor, including the effects of supply voltage, resistance, inductance, torque constant, back EMF constant, inertia, damping, and load torque.
The simulation runs for a specified duration, updating the motor's current and angular velocity at each time step. The results are plotted to visualize the motor's current, angular velocity, and RPM over time.
The motor parameters and simulation parameters can be adjusted to observe different behaviors of the motor under various conditions.
"""

import numpy as np
import matplotlib.pyplot as plt

#Motor Parameters
V_supply = 12.0  # Supply voltage in volts, experiment 1
#V_supply = 6.0 #experiment 2
R=2
L=0.5
Kt=0.1
Ke=0.1
#J=0.02
J=0.1#experiment 4
b=0.02
tau_load=0.05#experiment 3

#Simulation Parameters
dt=0.001
simulation_time=5.0

time = np.arange(0, simulation_time, dt)

#initial conditions
current=0.0
omega=0.0

current_history=[]
omega_history=[]
rpm_history=[]

for t in time:

    voltage=V_supply

    #electrical dynamics
    di_dt = (voltage - R * current - Ke * omega) / L

    #mechanical dynamics
    #domega_dt = (Kt * current - b * omega) / J
    domega_dt = (Kt * current - b * omega - tau_load) / J #experiment 3

    #euler integration
    current += di_dt * dt
    omega += domega_dt * dt

    #store history
    current_history.append(current)
    omega_history.append(omega)
    rpm_history.append(omega * 60 / (2 * np.pi))  # Convert rad/s to RPM

#Plotting results
plt.figure(figsize=(12, 8))
plt.subplot(3, 1, 1)    
plt.plot(time, current_history)
plt.xlabel('Time (s)')
plt.ylabel('Current (A)')
plt.title('DC Motor Simulation')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(time, omega_history)
plt.xlabel('Time (s)')
plt.ylabel('Angular Velocity (rad/s)')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(time, rpm_history)
plt.xlabel('Time (s)')
plt.ylabel('RPM')
plt.grid(True)

plt.tight_layout()
plt.show()
