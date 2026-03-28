arr = [1, 0, 2, 0, 4, 0, 5]

for i in arr:
    if i == 0:
        arr.remove(i)
        arr.append(i)
print(arr)