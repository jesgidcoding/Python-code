from math import pi

num_1 = int(input("The first value = "))
op = str(input("The operator = "))
num_2 = int(input("The second value = "))

result = 0
if op == "+":
    result = num_1 + num_2
elif op == "-":
    result = num_1 - num_2
elif op == "*":
    result = num_1 * num_2
elif op == "/":
    result = num_1 / num_2
elif op == "pi":
    result = num_1 * pi * num_2
else:
    print("Wrong values")

print(f"{num_1} {op} {num_2} = {result}") 

