

# Level 2:
# Exercise 4:
# Remove duplicates nums = [3, 1, 3, 2, 1, 5] 
# Make a new list without duplicates, keeping the original order. Use a loop and not in, not set(). 

nums = [3, 1, 3, 2, 1, 5]
unique_nums = []

for num in nums:
    if num not in unique_nums:
        unique_nums.append(num)

print(unique_nums)
