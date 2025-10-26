# Q25: Find common letters in two strings using sets
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

common = set(s1) & set(s2)
print("Common letters:", common)