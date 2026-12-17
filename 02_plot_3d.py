import numpy as np
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [2, 4, 1, 3]
z = [5, 2, 6, 4]

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z)
ax.set_xlabel('Eixo X')
ax.set_ylabel('Eixo Y')
ax.set_zlabel('Eixo Z')

ax.set_xlim(0, 5)
ax.set_ylim(0, 5)
ax.set_zlim(0, 10)

plt.show()