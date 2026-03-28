import numpy as np
import nnfs

nnfs.init()  # 初始化随机数生成器

n_inputs = 2
n_neurons = 4

weights = 0.10 * np.random.rand(n_inputs, n_neurons)
print("权重矩阵:\n", weights)

biases = np.zeros((1, n_neurons))
print("偏置:\n", biases)    