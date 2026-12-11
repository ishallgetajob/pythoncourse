# slicing with skip value

word = "spongebob"
print(word[1:6:3]) #prints 'pg'
# the 1:6 prints index 1 to 5 i.e 'ponge'
# the 3 at last is just the gap from indexes thats 
# gon be included from 'ponge' i.e 'pg' which is the ans.

print(word[0::2]) #prints 'sogbb'
#here [0:] covers the chars from index 0 till the end i.e.
#'spongebob' and 2 is just the gap that filters the excluded
#letters out which results to the final output as 'sogbb'