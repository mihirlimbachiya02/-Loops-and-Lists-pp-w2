names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan",
         "Sneha", "Vivaan", "Isha", "Arjun", "Tara"]
marks = [78, 92, 65, 88, 45, 92, 59, 71, 83, 38]

total = 0
for m in marks:
    total += m
average = total / len(marks)

highest = max(marks)
lowest = min(marks)
topper = names[marks.index(highest)]
lowest_name = names[marks.index(lowest)]

above_average = 0
for m in marks:
    if m > average:
        above_average += 1

print("Student marks:")
for i in range(len(names)):
    print(f"  {names[i]}: {marks[i]}")
print(f"Topper: {topper} ({highest})")
print(f"Lowest scorer: {lowest_name} ({lowest})")
print(f"Class average: {average:.2f}")
print(f"Students above average: {above_average}")
