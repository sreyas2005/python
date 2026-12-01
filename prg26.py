
S = input("Enter a string:")
Count = {}
for ch in S:
    if ch in Count:
        Count[ch] = Count[ch] + 1
    else:
        Count[ch] = 1
print(Count)