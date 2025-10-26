# Q29: Find maximum and minimum values in a set
nums = {5, 1, 9, 3, 7}
max_val = None
min_val = None

for n in nums:
    if max_val is None or n > max_val:
        max_val = n
    if min_val is None or n < min_val:
        min_val = n

print("Maximum:", max_val)
print("Minimum:", min_val)