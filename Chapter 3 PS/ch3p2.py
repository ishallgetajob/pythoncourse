# Write a program to fill in a letter template given below with name and date.
# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''

str= ('''Dear <|Name|>,
         You are selected!
         <|Date|>
''')

print(str.replace("<|Name|>", "Isha").replace("<|Date|>", "11th December, 2026"))