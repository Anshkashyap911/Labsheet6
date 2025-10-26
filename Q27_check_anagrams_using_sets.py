# Q27: Check if two strings are anagrams using sets
s1 = input("Enter first string: ").replace(" ", "").lower()
s2 = input("Enter second string: ").replace(" ", "").lower()

if set(s1) == set(s2):
    print("The strings are anagrams (by letters used).")
else:
    print("Not anagrams.")