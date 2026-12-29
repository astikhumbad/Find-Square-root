import math

num = float(input("Enter a number: "))

if num >= 0:
    square_root = math.sqrt(num)
    print("Square root is:", square_root)
else:
    print("Square root is not a real number.")