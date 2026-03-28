String = input("Enter a string: ")

reversed_String = "".join(reversed(String))

if reversed_String == String:
    print("String is a Palindrome")
else:
    print("String is not a Palindrome")