
# Ask how many marks the user wants to enter
n = int(input("How many marks do you want to enter? "))

# Create an empty list
marks = []

# Read marks from the user
for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)

# Print the list
print("The marks are:", marks)
