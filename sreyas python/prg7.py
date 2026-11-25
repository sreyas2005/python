list_1 = input("Enter the first list of integers (separated by comma):")
list1 = [int(x) for x in list_1.split(',')]
list_2 = input("Enter the second list of integers (separated by comma):")
list2 = [int(x) for x in list_2.split(',')]
if len(list1) == len(list2):
    print("The lists are same length", len(list1))
else:
    print("The lists are not same length")
    print("The sum of element of list1:", sum(list1))