String = input("Enter a string: ")

reversed_String = String[::-1]
if reversed_String == String:
    print("String is a Palindrome")
else:
    print("String is not a Palindrome")