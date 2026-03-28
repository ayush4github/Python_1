a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

list1 = []
list2 = []
for i in range(1, a+1):
    if a % i == 0:
        list1.append(i)
for j in range(1, b+1):
    if b % j == 0:
        list2.append(j)
final_list = []
for element1 in list1:
    if element1 in list2:
        final_list.append(element1)
print(max(final_list))
