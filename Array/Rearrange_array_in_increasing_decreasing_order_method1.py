arr = list(map(int, input("Enter elements separated by space: ").split()))

arr.sort()
print("Increasing_Array: ", arr)
arr.sort(reverse=True)
print("Decreasing_Array: ", arr)