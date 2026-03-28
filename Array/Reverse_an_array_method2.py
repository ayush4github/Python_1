arr = list(map(int, input("Enter elements separted by space: ").split()))

n = len(arr)
left = 0
right = n-1

while right>left:
    arr[left], arr[right] = arr[right], arr[left]
    left = left +1
    right = right -1
print("Reverse_array: ", arr)