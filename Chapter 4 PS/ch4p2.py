# Write a program to accept marks of 6 students and display them in a sorted manner.

marks = []

spongebob = int(input("enter the marks of spongebob: "))
marks.append(spongebob)

patrick = int(input("enter the marks of patrick: "))
marks.append(patrick)

squidward = int(input("enter the marks of squidwardmrkrabs: "))
marks.append(squidward)

mrkrabs = int(input("enter the marks of mrkrabs: "))
marks.append(mrkrabs)

sandy = int(input("enter the marks of sandy: "))
marks.append(sandy)

gary = int(input("enter the marks of gary: "))
marks.append(gary)

print("The marks of 6 students are:", marks)

marks.sort()
print("The marks of 6 students IN ORDER are:", marks)
