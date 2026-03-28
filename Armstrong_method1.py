number = int(input("Enter your number: "))

original_number = number
sum_of_powers = 0

digits = len(str(number))

while number > 0:
    digit = number % 10
    sum_of_powers = sum_of_powers + digit ** digits
    number = number // 10

if sum_of_powers == original_number:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")