list1 = [10, 20, 30]

try:
    print(list1[5])
except IndexError:
    print("You're out of list range")
