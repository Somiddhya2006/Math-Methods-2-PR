import numpy as np
from scipy.integrate import quad

# Define the function to integrate
def f(x):
    return x**2

# Perform integration from 0 to 2
result, error = quad(f, 0, 2)

# Print results
print("Integral of x^2 from 0 to 2:", result)
print("Estimated error:", error)