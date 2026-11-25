s = input("Enter a String: ")
if s.endswith("ing"):
    s = s + "ly"
else:
    s = s + "ing"
print(s)