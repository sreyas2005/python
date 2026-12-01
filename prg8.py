str = input("Enter a string:")
fchar = str[0]
Str = str.replace(fchar,'$')
str = fchar+Str[1:]
print(str)
