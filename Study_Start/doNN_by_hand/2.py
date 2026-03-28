import numpy as np
def mse_loss(predicted, actual):
    return np.mean((predicted - actual) ** 2)

# 示例
predicted = np.array([0.5, 0.6, 0.1])
actual = np.array([0.5, 0.7, 0.2])
loss = mse_loss(predicted, actual)
print("MSE Loss:", loss)