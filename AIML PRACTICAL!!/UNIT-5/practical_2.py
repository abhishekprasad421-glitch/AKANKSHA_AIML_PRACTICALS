import numpy as np

data = np.array([10, 20, 30, 40, 50])

# Min-Max Scaling
minimum = np.min(data)
maximum = np.max(data)

minmax = (data - minimum) / (maximum - minimum)

# Standardization
mean = np.mean(data)
std = np.std(data)

standard = (data - mean) / std

print("Original Data:", data)
print("Min-Max Scaling:", minmax)
print("Standardization:", np.round(standard, 2))

#---------OUTPUT----------
# Original Data: [10 20 30 40 50]

# Min-Max Scaling:
# [0.   0.25 0.5  0.75 1.  ]

# Standardization:
# [-1.41 -0.71  0.    0.71  1.41]