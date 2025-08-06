import numpy as np
import matplotlib.pyplot as plt

# Initial uniform probability
space = np.linspace(0, 100, 100)
prob = np.ones_like(space) / len(space)

# Visualize initial wavefunction
plt.plot(space, prob, label="Initial")
plt.title("Quantum Superposition")
plt.legend()
plt.show()

# Simulate measurement collapse
collapsed_index = np.random.choice(len(space), p=prob)
collapsed_prob = np.zeros_like(prob)
collapsed_prob[collapsed_index] = 1.0

# Visualize collapse
plt.plot(space, collapsed_prob, color="red", label="After Measurement")
plt.title("Wavefunction Collapse")
plt.legend()
plt.show()
