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

# Part 1
# Work on a copy: we delete keys, and part 2 needs full dict
part1 = counts.copy()

# Three times: take ID with the highest count, then remove it from dict
num1 = max(part1, key=part1.get)
del part1[num1]

num2 = max(part1, key=part1.get)
del part1[num2]

num3 = max(part1, key=part1.get)
del part1[num3]

print("Part 1:", num1, num2, num3, num1 * num2 * num3)

# Part 2
part2 = counts.copy()

# Take ID with the lowest count
num1 = min(part2, key=part2.get)
del part2[num1]

num2 = min(part2, key=part2.get)
del part2[num2]

num3 = min(part2, key=part2.get)
del part2[num3]

print("Part 2:", num1, num2, num3, num1 * num2 * num3)
