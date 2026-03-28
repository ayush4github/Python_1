number = int(input("Enter your number: "))

original_number = number
digits = len(str(number))
sum_of_numbers= 0

for digit in str(number):
    sum_of_numbers = sum_of_numbers + int(digit)**digits

if sum_of_numbers == original_number:
    print("Armstrong Number")
else: 
    print("Not an Armstrong Number")