import numpy as np
import nnfs
from nnfs.datasets import spiral_data

nnfs.init()  # 初始化随机数生成器

class Layer_Dense:
    def __init__(self, n_inputs, n_neurons):
        self.weights = 0.10 * np.random.rand(n_inputs, n_neurons)
        self.biases = np.zeros((1, n_neurons))

    def forward(self, inputs):
        self.output = np.dot(inputs, self.weights) + self.biases

# 示例
x, y = spiral_data(100, 3)
layer1 = Layer_Dense(2, 3)
layer1.forward(x)
print(layer1.output[:5])