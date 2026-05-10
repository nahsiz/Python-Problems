
word=str(input("Enter the letter:"))

if word in ("aeiouAEIOU"):

    print("The letter is a vowel.")
else:
    print("The letter is not a vowel.")

print("The number of vowels in the string is:", word.count("aeiouAEIOU"))