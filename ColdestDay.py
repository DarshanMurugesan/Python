temperatures = [31, 29, 34, 36, 30]
lowest = temperatures[0]
for i in temperatures:
    if i < lowest:
        lowest = i
print("Lowest temperature:", lowest)