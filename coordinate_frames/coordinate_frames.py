import numpy as np
import matplotlib.pyplot as plt

def plot_frame(origin, rotation, label, ax):

    colors = ['r', 'g', 'b']
    labels = ['X', 'Y', 'Z']
    axis=rotation

    for i in range(3):
        direction = axis[:, i]
        ax.quiver(
            origin[0], origin[1], origin[2],
            direction[0], direction[1], direction[2],
            length=1,
            color=colors[i],
            normalize=True,
        )
        ax.text(
            origin[0] + direction[0],
            origin[1] + direction[1],
            origin[2] + direction[2],
            labels[i],
        )       

    ax.text(*origin,label)

world_origin = np.array([0, 0, 0])
world_rotation = np.eye(3)

base_origin = np.array([2,2,0])
base_rotation = np.array([
    [0, -1, 0],
    [1,  0, 0],
    [0,  0, 1]
])

fig=plt.figure(figsize=(8, 8))
ax=fig.add_subplot(111, projection='3d')

plot_frame(world_origin, world_rotation, 'World Frame', ax)
plot_frame(base_origin, base_rotation, 'Base Frame', ax)

ax.set_xlim([-1, 5])
ax.set_ylim([-1, 5])
ax.set_zlim([-1, 4])

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('World and Robot Base Coordinate Frames')
plt.show()
