import numpy as np 

prices_list = [5 + (i * 37) % 496 for i in range(200000)]

# print(prices_list)

prices_arr = np.array(prices_list)
print(len(prices_list))
print(prices_arr.size)
print(prices_arr.sum())

