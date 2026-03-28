input = [1.0 , 2.0 , 3.0 , 2.5]
weights1 = [0.2 , 0.8 , -0.5 , 1.0]
weight2 = [0.1 , -0.9 , 0.3 , 0.7]
weight3 = [0.3 , 0.5 , -0.2 , 0.8]
bias1 = 2.0
bias2 = 3.0
bias3 = 0.5

outputs = [
    input[0] * weights1[0] + input[1] * weights1[1] + input[2] * weights1[2] + input[3] * weights1[3] + bias1,
    input[0] * weight2[0] + input[1] * weight2[1] + input[2] * weight2[2] + input[3] * weight2[3] + bias2,
    input[0] * weight3[0] + input[1] * weight3[1] + input[2] * weight3[2] + input[3] * weight3[3] + bias3
]

print(outputs)