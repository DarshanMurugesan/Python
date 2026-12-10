roll_numbers = [101, 105, 102, 108, 103]
search = int(input("Enter roll number: "))
found = False
for i in range(len(roll_numbers)):
    if roll_numbers[i] == search:
        print("Position:", i + 1)
        found = True
        break
if found == False:
    print("Not found")