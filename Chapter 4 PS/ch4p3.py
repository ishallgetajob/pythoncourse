# Check that a tuple type cannot be changed in python

tuple = (3, "apples", "tall", 67.0, "six seven")
print (tuple)

# tuple[0] = 4
# print(tuple) #error occurs as we cannot replace the element with a new value
#              #which proves tuple is immutable unlike lists

print(tuple.index(67.0)) #prints the index of 67.0 i.e 3
print(tuple)