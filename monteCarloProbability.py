import numpy as np 

simulations = 100000

results= np.random.binomial(100, 0.5, simulations)

p_value = np.mean(results >= 65)

print("P-Value: ", p_value)
