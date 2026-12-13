# Create two variables a = 10 and b = 20. Swap their values without directly assigning 10 to a and 20 to b.

a=17
b=59
print(f"before swapping:\na={a} , b={b} ")

b-=a #b=42
a+=b #a=59
b=a-b #59-42=17
print(f"after swapping:\na={a} , b={b} ")

