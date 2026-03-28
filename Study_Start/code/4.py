import numpy as np

inputs = [1, 2, 3, 2.5]
weights = [
    [0.2, 0.8, -0.5, 1.0],
    [0.1, -0.9, 0.3, 0.7],
    [0.3, 0.5, -0.2, 0.8]
]
biases = [2.0, 3.0, 0.5]
outputs = np.dot(weights, inputs) + biases
print(outputs)