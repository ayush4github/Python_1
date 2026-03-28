arr = list(map(int, input("Enter elements separated by space: ").split()))

count = 0

maximum_number = float('-inf')

for element in arr:
    if element > maximum_number:
        maximum_number = element
        count +=1
print(count)