def dash_join(s):
    result = ""
    for i in range(len(s)):
        result = result + s[i]
        if i < len(s) - 1:
            result = result + "-"
    return result
s = input("Enter a string: ")
print("Result:", dash_join(s))
