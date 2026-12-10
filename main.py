from Math_too import factorial

from ls import double
print("The value of 2x5 is", double(5))
for i in range(1, 11):
    print(f"2 x {i} = {double(i)}")
for i in range(100, 1, -1):
    print(factorial(i))