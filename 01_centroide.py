import numpy as np

pontos = np.random.rand(1000, 3)

print("Shape:", pontos.shape)

centroide = np.mean(pontos, axis=0)

print("Centroide:", centroide)