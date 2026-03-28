def find_POD(number):
    
    result = 1
    digit = 0

    while number > 0:
        digit = number % 10
        result = result * digit
        number = number // 10
    print(result)
num = int(input("Enter a number: "))
find_POD(num)