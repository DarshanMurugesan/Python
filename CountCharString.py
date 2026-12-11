def count_char(s, ch):
    count = 0
    for i in s:
        if i == ch:
            count += 1
    return count
s = input("Enter a string: ")
ch = input("Enter a character: ")
print("Character count:", count_char(s, ch))
