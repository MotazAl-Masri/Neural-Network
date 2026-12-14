#calculating loss in neural network
import numpy as np
import math as mt

softmax_output = [0.7, 0.1, 0.2]
target_output = [1, 0, 0]
loss = -(mt.log(softmax_output[0]) * target_output[0] + 
         mt.log(softmax_output[1]) * target_output[1] + 
         mt.log(softmax_output[2]) * target_output[2])
print(loss)
loss = -(mt.log(softmax_output[0]))
print(loss)