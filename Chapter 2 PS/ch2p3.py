# Check the type of variable assigned using input() function

a = input("enter some value: ")
print(type(a)) #------> prints str

# t = float(a) #------> prints bool
# print(type(t))
# or we can just
print(type(float(a)))