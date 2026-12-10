with open("story.txt", "r") as file:
    count = 0
    for line in file:
        if not line.startswith("T"):
            count += 1

print("Number of lines not starting with 'T':", count)
