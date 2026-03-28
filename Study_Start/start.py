weights = [[0.2,0.8,-0.5,1],[0.5,-0.91,0.26,-0.5],[-0.26,-0.27,0.17,0.87]]

dL1= []

for neuron in weights:
    neuron_dL1 = []
    for weight in neuron:
        if weight >= 0:
            neuron_dL1.append(1)
        else:
            neuron_dL1.append(0)
    dL1.append(neuron_dL1)
print(dL1)