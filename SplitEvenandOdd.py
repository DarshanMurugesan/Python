numbers = [10,15,22,25,30,35]
even = []
odd = []
for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
        print("Even numbers:",even)
        print("Odd numbers:",odd)