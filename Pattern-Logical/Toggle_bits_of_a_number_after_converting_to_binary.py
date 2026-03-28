n = input("Enter the number: ")

binary = bin(n)[2:]

toggled = ""

for bit in binary:
    if bit == '0':
        toggled += '1'
    else:
        toggled += '0'

print("Toggled decimal: ", toggled)
print("Decimal value: ", int(toggled, 2))