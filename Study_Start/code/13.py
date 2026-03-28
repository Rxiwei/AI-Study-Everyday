import matplotlib.pyplot as plt
import numpy as np
import nnfs 
from nnfs.datasets import vertical_data

nnfs.init()

class Layer_Dense:
    def __init__(self, n_inputs, n_neurons):
        self.weights = 0.10 * np.random.rand(n_inputs, n_neurons)
        self.biases = np.zeros((1, n_neurons))

    def forward(self, inputs):
        self.output = np.dot(inputs, self.weights) + self.biases

x,y = vertical_data(samples=100,classes=3)

dense1 = Layer_Dense(2,3)
