# Label the program written in problem 4 with comments.

# imports the built in os module
import os

# os.listdir() le directory ma vako files return garcha
# contents ma return vako files ko list store huncha
contents = os.listdir("C:/Editing/VIDEO CLIPS")

# sabai files list navaye samma loop chalauncha
for item in contents:
    print(item)