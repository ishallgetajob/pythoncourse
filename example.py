#mutability of lists

lists = [3, "apples", "tall", 6.4]

print(lists)
#lists are mutable i.e if we modify them, then the original value will be lost

lists[0] = 4
print(lists) #3 is replaced by 4

#some list methods

lists.append("six seven")
print(lists) #appends six seven at the end of the list

lists.reverse()
print(lists) #reverses the list

lists.insert(2, "hello") #this will add 'hello' at index 2
print(lists)

lists.pop(2) #deletes/pops ELEMENT AT INDEX 2
print(lists)

lists.remove("tall") #deletes ELEMENT NAMED tall
print(lists)


l1 = [5,23,54,1,12,35]

l1.sort() #sorts the list in ascending order
print(l1)

l1.reverse() #reverses the list or if we wanna sort it in desc order, we can
print(l1) #just combine both sort and reverse functions

l1.insert(1, 47)
print(l1)
