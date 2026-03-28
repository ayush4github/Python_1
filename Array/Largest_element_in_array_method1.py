arr = list(map(int, input("Enter elements separated by space: ").split()))
largest = 0
for element in arr:
    if element > largest:
        largest = element
print("Largest element: ", largest)