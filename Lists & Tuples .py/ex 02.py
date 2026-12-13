# Exercise 2:
# Marks report marks = [78, 92, 65, 88, 54]
# Print the total, the average, the highest, the lowest, and how many marks are above 70 (use a loop). 


marks = [78, 92, 65, 88, 54]

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

# Loop to count marks above 70
above_70 = 0
for mark in marks:
    if mark > 70:
        above_70 += 1

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Marks above 70:", above_70)

