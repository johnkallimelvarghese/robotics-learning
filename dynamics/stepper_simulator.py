"""
This script simulates a stepper motor's angular position over time based on its step angle and pulse frequency.
The simulation calculates the total number of steps required to reach a target angle and generates a step position profile over time. 
The results are visualized using a step plot, showing the angular position of the stepper motor as it moves towards the target angle. 
The total number of steps, final angle, and total movement time are printed for reference.
"""
import numpy as np
import matplotlib.pyplot as plt

#motor parameters
step_angle=1.8
pulse_frequency=100

target_angle=90
total_steps=int(target_angle/step_angle)

#time between pulses
pulse_interval=1/pulse_frequency

#generate step positions

angles = np.arange(0, total_steps+1) * step_angle
time=np.arange(0,total_steps+1)*pulse_interval

plt.figure(figsize=(9, 5))

plt.step(
    time,
    angles,
    where="post"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Angular position (degrees)")
plt.title("Stepper Motor Position")
plt.grid()
plt.show()

print("Total steps:", total_steps)
print("Final angle:", angles[-1])
print("Movement time:", time[-1], "seconds")
