number = input("Enter your number: ")

if number == number[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")