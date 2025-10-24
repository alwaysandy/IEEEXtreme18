# import math
# import numpy as np
# import re
#
# N = float(input())
# if N == 0:
#     print(-1)
# x = math.log(N, 10) / math.log(3, 10)
#
# if not x.is_integer() or x < 0:
#     round(x, 10)
#     # str_value = str(x)
#     # str_decimal = str_value.split(".")[1]
#     # if re.search(r'9+$', str_value):
#     #     print(int(x)+1)
#     # elif re.search(r'^0+1$', str_value):
#     #     print(int(x))
#     # else:
#         # print(-1)
# else:
#     print(int(x))
#
# # N = float(input())
# # i = 3
# # exp = 1
# # while i < N:
# #     i *= 3
# #     exp += 1
# #
# # if N == 1:
# #     print(0)
# # elif i == N:
# #     print(exp)
# # else:
# #     print(-1)
# # math.log(int(input()))
import math


def calculate_x(N):
    if N <= 0:
        raise ValueError("N must be a positive number.")

    # Calculate log base 3 of N
    x = math.log(N) / math.log(3)

    if abs(x - round(x)) < 1e-10:  # Precision threshold
        return round(x)  # Round to nearest integer if close enough
    else:
        return x  # Return as float otherwise


# Example usage:
N = 243
x_value = calculate_x(N)
print(f"The value of x where 3^x = {N} is: {x_value}")