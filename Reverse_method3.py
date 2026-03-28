number = int(input("Enter your number: "))

digits = len(str(number))
new_number = 0
power = digits-1
for i in range(0, digits):
    remainder = number % 10
    new_number = ((new_number) + remainder*(10**power))
    power = power-1
    number = number // 10
print(new_number)