import numpy as np 

prices_list = [5 + (i * 37) % 496 for i in range(200000)]

# print(prices_list)

prices_arr = np.array(prices_list)
print(len(prices_list))
print(prices_arr.size)
print(prices_arr.sum())


import time 
 
list_times = []

for i in range(3): 
    start = time.perf_counter()
    
    
    gst_list =[price * 1.18 for price in prices_list]

end = time.perf_counter()

list_times.append(end-start)

best_list_time = min(list_times)


array_times = []

for i in range(3):
    start = time.perf_counter()

    gst_arr = prices_arr * 1.18

    end = time.perf_counter()

    array_times.append(end - start)

best_array_time = min(array_times)



speed_up = best_list_time / best_array_time


print(f"List comprehension time: {best_list_time * 1000:.2f} ms")
print(f"NumPy vectorisation time: {best_array_time * 1000:.2f} ms")
print(f"Speed-up ratio: {speed_up:.1f}x")