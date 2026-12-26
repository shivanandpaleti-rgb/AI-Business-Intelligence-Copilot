import numpy as np

sales = np.array([
    [5000, 7000, 6000],
    [4000, 8000, 9000]
])

print("Sales Data:")
print(sales)

print("Dimensions:", sales.ndim)
print("Shape:", sales.shape)

print("Hyderabad Sales:", sales[0])
print("Chennai Sales:", sales[1])