import numpy as np

layer_outputs = np.array([[4.8, 1.21, 2.385],
                         [8.9, 0.1, -1.2],
                         [1.41, 1.051, 0.026]])

print(np.sum(layer_outputs))
print(np.sum(layer_outputs, axis=0))
print(np.sum(layer_outputs, axis=0, keepdims=True))
print(np.sum(layer_outputs, axis=-1))