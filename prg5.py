user_input = input("Enter integers separated by spaces: ")

numbers = [int(x) for x in user_input.split()]

result = []

for num in numbers:
    if num > 100:
        result.append("Over")
    else:
        result.append(num)

print("Modified list:", result)