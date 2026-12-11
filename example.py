#string functions

word = "spongebob"

print("length of the string: ", len(word))

print("string ends with bob?", word.endswith("bob"))

print("string starts with bob?", word.startswith("bob"))

print("string starts with spong?", word.startswith("spong"))

print("find b:", word.find("b"))

str = "i am so cool and funny"

print("Capitalize the first character:", str.capitalize())

print("Replace 'funny' with 'niche':", str.replace("funny", "niche"))

print("How many number of n's?", str.count("n"))