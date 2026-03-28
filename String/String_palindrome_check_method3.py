String = input("Enter a string: ")

reversed_String = ""

for character in String:
    reversed_String = character + reversed_String

if reversed_String == String:
    print("String is a Palindrome")
else:
    print("String is not a Palindrome")