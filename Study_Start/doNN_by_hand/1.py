import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

class NeuralNetwork:
    def __init__(self, input_size, hidden_size, output_size):
        self.weights1 = np.random.rand(input_size, hidden_size)
        self.weights2 = np.random.rand(hidden_size, output_size)

    def forward(self, input_data):
        self.layer1 = sigmoid(np.dot(input_data, self.weights1))
        output = sigmoid(np.dot(self.layer1, self.weights2))
        return output
    
# 示例
input_data = np.array([1, 2, 3])
nn = NeuralNetwork(3, 4, 1)
output = nn.forward(input_data)
print("神经网络输出:", output)

