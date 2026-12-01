from pathlib import Path

input_path = Path(__file__).parent / "1.txt"

# Read the whole file
text = input_path.read_text()

# Split on whitespace/newlines and convert each string to int
ids = [int(line) for line in text.split()]

# Count occurrences of each ID: {id: count}
counts = {}
for num in ids:
    counts[num] = counts.get(num, 0) + 1

# Three times: take ID with the highest count, then remove it from dict
num1 = max(counts, key=counts.get)
del counts[num1]

num2 = max(counts, key=counts.get)
del counts[num2]

num3 = max(counts, key=counts.get)
del counts[num3]

result = num1 * num2 * num3
print(num1, num2, num3)
print(result)
