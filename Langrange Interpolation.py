import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange

# Data points
x = np.array([0, 1, 2])
y = np.array([1, 3, 2])

# Create Lagrange polynomial
f = lagrange(x, y)

# New x values for smooth curve
x_new = np.linspace(-1, 3, 100)

# Plot
plt.figure(figsize=(10, 8))
plt.plot(x_new, f(x_new), label="Lagrange Polynomial")
plt.scatter(x, y, color='red', label="Data Points")

plt.title("Lagrange Interpolation")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid()

plt.show()

# Print polynomial and example value
print("Interpolating Polynomial:")
print(f)

print("Value at x = 1.5:", f(1.5))