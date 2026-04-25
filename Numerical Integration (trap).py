import numpy as np
from scipy.integrate import trapezoid as trapz

# Define x values
x = np.linspace(0, 2, 100)

# Define function values y = x^2
y = x**2

# Apply trapezoidal integration
result = trapz(y, x)

# Print result
print("Integral of x^2 from 0 to 2 (Trapezoidal Rule):", result)