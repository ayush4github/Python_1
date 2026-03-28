arr = list(map(int, input("Enter elements separted by space: ").split()))

largest = float('-inf')
second_largest = float('-inf')

for element in arr:
    if element > largest:
        second_largest = largest
        largest = element
    elif element > second_largest and element != largest:
        second_largest = element
if second_largest == float('-inf'):
    print(-1)
else:
    print(second_largest)