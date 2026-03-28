arr = list(map(int, input("Enter elements separted by spaces: ").split()))

sum = 0

for element in arr:
    sum = sum + element
print(sum)