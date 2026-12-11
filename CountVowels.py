def count_vowels(s):
    count = 0
    for i in s:
        if i.Lower() in "aeiou":
            count += 1
            return count
        s = input("Enter a string:")
        print("Number of vowels:", count_vowels(s))