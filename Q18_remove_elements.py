# Q18: Remove all elements of one set from another set
a = {1, 2, 3, 4, 5}
b = {2, 4}
a.difference_update(b)
print("After removing elements of b from a:", a)