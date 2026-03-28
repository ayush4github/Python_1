number = input("Enter a number: ")

product = 1

for digit in number:
    product = product * int(digit)

print("Product of digits is: ", product)