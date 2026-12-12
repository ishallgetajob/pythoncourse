# Write a program to sum a list with 4 numbers.

numbers = []

n1=int(input("enter num1: "))
numbers.append(n1)

n2=int(input("enter num2: "))
numbers.append(n2)

n3=int(input("enter num3: "))
numbers.append(n3)

n4=int(input("enter num4: "))
numbers.append(n4)

print(f"The sum of given numbers is {sum(numbers)}")