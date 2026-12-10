temperatures = [31, 29, 34, 36, 30]
highest = temperatures[0]
for i in temperatures:
    if i > highest:
        highest = i
print("Highest temperature:", highest)