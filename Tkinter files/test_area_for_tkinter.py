from math import factorial

#x_per_r
x, r = 8, 2

result = factorial(x) / factorial(x - r) * ( 1 / factorial(r))
print(result)
