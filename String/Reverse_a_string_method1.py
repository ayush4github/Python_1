input_String = input("Enter your string: ")

reversed_String = ""
for character in input_String:
    reversed_String = character + reversed_String
print(reversed_String)