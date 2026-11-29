# basic neural network raw python code
# we have one neuron with 3 inputs, 1 output, and one bias

inputs = [1.2, 5.1, 2.1]

weights = [3.1, 2.1, 8.7]

bias = 3

output = 0

for i in range(3):
    output += inputs[i]* weights[i]
output += bias
print(output)

# now we will calculate one of the output layer neurons in a neural network with 4 inputs, 1 output, and one bias

inputs = [1, 2, 3, 2.5]

weights = [0.2, 0.8, -0.5, 1.0]

bias = 2

output = 0

for i in range(4):
    output += inputs[i]* weights[i] 

output += bias

print(output)

#now we will calculate 3 neurons of the output layer neurons in a neural network with 4 inputs, 1 output, and one bias

inputs   = [1, 2, 3, 2.5]

weights = [
            [0.2, 0.8, -0.5, 1.0],
            [0.5, -0.91, 0.26, -0.5],
            [-0.26, -0.27, 0.17, 0.87]
            ]

biases = [2, 3, 0.5]

output = []

for neuron_weights, neuron_bias in zip(weights, biases):
    neuron_output = 0
    for n_input, weight in zip(inputs, neuron_weights):
        neuron_output += n_input * weight
    neuron_output += neuron_bias
    output.append(neuron_output)
print(*output)