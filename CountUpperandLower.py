def count_upper_lower(s):
    upper = 0
    lower = 0

    for i in s:
        if i.isupper():
            upper += 1
        elif i.islower():
            lower += 1

    return "Capital letters: " + str(upper) + ", Small letters: " + str(lower)


s = input("Enter a string: ")
print(count_upper_lower(s))