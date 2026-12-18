"""
PID Motor Controller Simulation
This script simulates a PID controller for a DC motor using the dynamics of the motor and a PID control algorithm. 
The simulation models the electrical and mechanical dynamics of the motor, including the effects of supply voltage, resistance, inductance, torque constant, back EMF constant, inertia, and damping. 
The PID controller adjusts the PWM duty cycle to control the motor speed to reach a target RPM.
The simulation includes a disturbance load applied to the motor after a certain time, and the results are plotted to show the actual motor speed, target speed, duty cycle, current, and speed error over time. The final results are printed for reference.
"""

import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. DC MOTOR PARAMETERS
# =====================================

V_supply = 12.0

R = 2.0
L = 0.5

Kt = 0.1
Ke = 0.1

J = 0.02
b = 0.02


# =====================================
# 2. SIMULATION PARAMETERS
# =====================================

dt = 0.001
simulation_time = 5.0

time = np.arange(0, simulation_time, dt)

target_rpm = 100.0


# =====================================
# 3. PID PARAMETERS
# =====================================

# Kp = 0.006
# Ki = 0.025
# Kd = 0.0005

##P controller
# Kp = 0.006
# Ki = 0.0
# Kd = 0.00

##PI controller
Kp = 0.006
Ki = 0.025
Kd = 0.0

integral_error = 0.0

previous_measured_rpm = 0.0

duty_cycle = 0.0


# =====================================
# 4. MOTOR INITIAL CONDITIONS
# =====================================

current = 0.0
omega = 0.0


# =====================================
# 5. DATA STORAGE
# =====================================

rpm_history = []
target_history = []

duty_history = []
current_history = []

error_history = []
load_history = []


# =====================================
# 6. SIMULATION LOOP
# =====================================
for t in time:

    actual_rpm = omega * 60 / (2 * np.pi)
    error = target_rpm - actual_rpm

    P=Kp * error

    derivative=(actual_rpm - previous_measured_rpm) / dt
    D=-Kd * derivative #negative sign because as motor speed increases, we generally want to reduce the controller output to prevent excessive acceleration.

    candidate_integral=integral_error + error * dt
    I=Ki * candidate_integral
    

    # Saturation and simple anti-windup
    raw_output = P + I + D
    if 0<= raw_output <= 1.0:
        integral_error = candidate_integral
    elif raw_output >1 and error < 0:
        integral_error = candidate_integral
    elif raw_output < 0 and error > 0:
        integral_error = candidate_integral

    I=Ki * integral_error
    duty_cycle=np.clip(P + I + D, 0, 1.0)

    #Remember the previous measured RPM for the next iteration
    previous_measured_rpm = actual_rpm

    #pwm average voltage modal
    voltage = duty_cycle * V_supply

    #external load disturbance
    if t>2.5:
        tau_load = 0.03
    else:
        tau_load = 0.0

    #motor electrical dynamics
    di_dt = (voltage - R * current - Ke * omega) / L
    #motor mechanical dynamics
    domega_dt = (Kt * current - b * omega - tau_load) / J

    #Euler integration
    current += di_dt * dt
    omega += domega_dt * dt

    #store data for plotting
    rpm_history.append(actual_rpm)  
    target_history.append(target_rpm)
    duty_history.append(duty_cycle*100)  # convert to percentage
    current_history.append(current)
    error_history.append(error)
    load_history.append(tau_load)

#=====================================
# 7. PLOT RESULTS
# =====================================

plt.figure(figsize=(11, 10))

plt.subplot(4, 1, 1)

plt.plot(time, rpm_history, label="Actual RPM")
plt.plot(
    time,
    target_history,
    "--",
    label="Target RPM"
)

plt.axvline(
    2.5,
    linestyle=":",
    label="Load applied"
)

plt.ylabel("RPM")
plt.title("PID Motor Speed Control")
plt.legend()
plt.grid()


plt.subplot(4, 1, 2)

plt.plot(time, duty_history)

plt.ylabel("Duty Cycle (%)")
plt.grid()


plt.subplot(4, 1, 3)

plt.plot(time, current_history)

plt.ylabel("Current (A)")
plt.grid()


plt.subplot(4, 1, 4)

plt.plot(time, error_history)

plt.xlabel("Time (seconds)")
plt.ylabel("Speed Error (RPM)")
plt.grid()


plt.tight_layout()
plt.show()


# =====================================
# 8. FINAL RESULTS
# =====================================

print("Final motor speed:",
      round(rpm_history[-1], 2), "RPM")

print("Target motor speed:",
      target_rpm, "RPM")

print("Final PWM duty cycle:",
      round(duty_history[-1], 2), "%")

print("Final motor current:",
      round(current_history[-1], 3), "A")

