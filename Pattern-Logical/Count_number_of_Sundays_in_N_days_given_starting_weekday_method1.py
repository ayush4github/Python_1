n = input("Enter number of days: ")
start_day = input("Enter starting day of the week: ")

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

Starting_day_index = days.index(start_day)

sunday_count = 0

for i in range(n):
    if days[index] == "Sunday":
        sunday_count += 1
        index = (index + 1) % 7
print(sunday_count)