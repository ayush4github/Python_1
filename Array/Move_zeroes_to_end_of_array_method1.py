arr = [1, 0, 2, 0, 4, 0, 5]

position = 0

for i in range(len(arr)):
    if arr[i] != 0:
        arr[position], arr[i] = arr[i], arr[position]
        position = position + 1
print("Array after moving zeroes: ", arr)