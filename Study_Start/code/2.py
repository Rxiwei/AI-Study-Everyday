inputs = [1.0, 2.0, 3.0, 2.5]
weights = [
    [0.2, 0.8, -0.5, 1.0],
    [0.1, -0.9, 0.3, 0.7],
    [0.3, 0.5, -0.2, 0.8]
]

biases = [2.0, 3.0, 0.5]

for neuron_weights, neuron_bias in zip(weights, biases):
    output = 0
    for n_input, weight in zip(inputs, neuron_weights):
        output += n_input * weight
    output += neuron_bias
    print(output)