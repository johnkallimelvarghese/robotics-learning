"""
This script simulates a PWM-controlled DC motor and visualizes its current, angular velocity, and RPM over time for different duty cycles.
The simulation uses Euler integration to model the electrical and mechanical dynamics of the motor, including the effects of supply voltage, resistance, inductance, torque constant, back EMF constant, inertia, and damping.
The PWM signal is generated based on the specified frequency and duty cycle, and the motor's response is computed for each duty cycle. The results are plotted to show how the motor's behavior changes with different PWM duty cycles.
"""
import numpy as np
import matplotlib.pyplot as plt

#Motor Parameters
V_supply = 12.0  # Supply voltage in volts
R=2
L=0.5
Kt=0.1
Ke=0.1
J=0.02
b=0.02

#simulation Parameters
dt=0.001
simulation_time=5.0

frequency=100
duty_cycles=[0.25,0.5,0.75,1.0]

time = np.arange(0, simulation_time, dt)

#pwm signal generation
def pwm_signal(t,frequency, duty_cycle,voltage):

    period=1.0/frequency
    phase=t%period
    if phase<duty_cycle*period:
        return voltage

    else:
        return 0.0

def simulate_motor(duty_cycle):
    current=0.0
    omega=0.0

    current_history=[]
    omega_history=[]
    rpm_history=[]

    for t in time:

        voltage=pwm_signal(t,frequency,duty_cycle,V_supply)

        #electrical dynamics
        di_dt = (voltage - R * current - Ke * omega) / L

        #mechanical dynamics
        domega_dt = (Kt * current - b * omega) / J

        #euler integration
        current += di_dt * dt
        omega += domega_dt * dt

        #store history
        current_history.append(current)
        omega_history.append(omega)
        rpm_history.append(omega * 60 / (2 * np.pi))  # Convert rad/s to RPM

    return current_history, omega_history, rpm_history

results = {}
for duty_cycle in duty_cycles:
    results[duty_cycle] = simulate_motor(duty_cycle)

#plot current
plt.figure(figsize=(12, 5))
for duty_cycle in duty_cycles:
    current, omega, rpm = results[duty_cycle]
    plt.plot(time, current,  label=f"{duty_cycle * 100:.0f}% duty_cycle")
plt.title("Motor Current vs Time for Different Duty Cycles")
plt.xlabel("Time (s)")
plt.ylabel("Current (A)")
plt.legend()
plt.grid(True)
plt.show()

#plot omega
plt.figure(figsize=(12, 5))
for duty_cycle in duty_cycles:
    current, omega, rpm = results[duty_cycle]
    plt.plot(time, omega,  label=f"{duty_cycle * 100:.0f}% duty_cycle")
plt.title("Motor Angular Velocity vs Time for Different Duty Cycles")
plt.xlabel("Time (s)")
plt.ylabel("Angular Velocity (rad/s)")
plt.legend()
plt.grid(True)
plt.show()  

#plot rpm
plt.figure(figsize=(12, 5))     
for duty_cycle in duty_cycles:
    current, omega, rpm = results[duty_cycle]
    plt.plot(time, rpm,  label=f"{duty_cycle * 100:.0f}% duty_cycle")
plt.title("Motor Speed Response")
plt.xlabel("Time (seconds)")
plt.ylabel("RPM")
plt.legend()
plt.grid()
plt.show()

# Print final results
print("\nFINAL MOTOR SPEEDS")

for duty in duty_cycles:

    current, omega, rpm = results[duty]

    print(
        f"Duty: {duty * 100:.0f}% | "
        f"Current: {current[-1]:.3f} A | "
        f"Speed: {rpm[-1]:.2f} RPM"
    )
