votes = ["A", "B", "A", "C", "A", "B"]
count = 0
for i in votes:
    if i == "A":
        count += 1
print("Votes for A:", count)