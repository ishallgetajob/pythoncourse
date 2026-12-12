#tuples

#they are immutable unlike lists
#denoted using ()

# tuples = () #represents empty tuple
# tuples = (1,) #represents single tuple
tuples = (1, "spongebob", "patrick", 2, "patrick")
print(tuples)

t = tuples.count("patrick") #counts the no. of data
print(t)

print(tuples) #does not change the original items

t = tuples.index("patrick") #returns the index position of the value
print(t)

print(len(tuples)) #returns the total no. of items