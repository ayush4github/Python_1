arr = list(map(int, input("Enter elements separated by space: ").split()))

n = len(arr)

odd = []
even = []

for i in range(n):
    if (i+1) % 2 == 0:
        even.append(arr[i])
    else:
        odd.append(arr[i])

print("Odd position elements:", odd)
print("Even position elements:", even)