import numpy as np 

prices_list = [5 + (i * 37) % 496 for i in range(200000)]

# print(prices_list)

prices_arr = np.array(prices_list)
print(len(prices_list))
print(prices_arr.size)
print(prices_arr.sum())

print('-----------------------------------------------------------')

gst_total = (prices_arr * 0.18).sum()

discount_total = (prices_arr * 0.95).sum()

gst_list_total = sum(prices_list)*0.18

discount_list_total = sum(prices_list) * 0.95

gst_check = abs(gst_total - gst_list_total) < 0.01

discount_check = abs(discount_total - discount_list_total) <0.01


print(f"total gst paybal (18%): {gst_total:2f}")
print(f"total value after 5% discount: {discount_total:2f}")


print(f"gst check : {gst_check}")
print(f"discount check : {discount_check}")