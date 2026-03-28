arr = [1, 0, 2, 0, 4, 0, 5]

non_zeroes = [x for x in arr if x != 0]
zeroes = [0] * arr.count(0)

result = non_zeroes + zeroes

print(result)