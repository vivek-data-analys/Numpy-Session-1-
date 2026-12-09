import numpy as np 

prices_list = [5 + (i * 37) % 496 for i in range(200000)]

# print(prices_list)

prices_arr = np.array(prices_list)
print(len(prices_list))
print(prices_arr.size)
print(prices_arr.sum())

print('------------------------------------------')


array_memory = prices_arr.nbytes

import sys




prices_small = np.array(prices_list,dtype=np.int16)
small_memory = prices_small.nbytes
list_memory = sys.getsizeof(prices_list) + sum(sys.getsizeof(p) for p in prices_list)
memory_ration = list_memory / small_memory
print(f"list memory : {list_memory / 1024:2f} KB")
print(f"array memory:{array_memory:,}bytes")
print(f"int16 meory: {small_memory:,} bytes")
print(f"list is {memory_ration:1f} times bigger than  int16 array")