import sys

print("Enter multiple sentences (press Ctrl+D or Ctrl+Z+Enter to end):")
sentences = sys.stdin.read().lower()

vowels = {}
total_count = 0

for char in sentences:
    if char in "aeiou":
        if char in vowels:
            vowels[char] += 1
        else:
            vowels[char] = 1
        total_count += 1

print(vowels)
print(f"The total number of vowels in all the lines is {total_count}")


