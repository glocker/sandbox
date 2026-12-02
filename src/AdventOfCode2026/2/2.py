from pathlib import Path

input_path = Path(__file__).parent / "2.txt"

# Remove trailing newline/whitespace
input = input_path.read_text().strip()

palette = "roygbv"
palette_length = len(palette)


def move(route):
    # Position inside cycle: 0 = r, 1 = o
    pos = 0  # always starts at red
    total = 0

    for step in route:  # step is already a letter: 'o', 'b', ...
        target = palette.index(step)

        # How many steps to target color
        distance = (target - pos) % palette_length
        if distance == 0:
            distance = palette_length

        total += distance
        pos = target

    return total

def rearrange(route):
    # How many of each color we have left: {'r': 3, 'o': 5, ...}
    counts = {color: route.count(color) for color in palette}

    pos = 0  # starts at red
    result = []

    for _ in range(len(route)):
        # Best choice: same color (distance 6), next one behind (distance 5) ...
        for back in range(palette_length):
            color = palette[(pos - back) % palette_length]
            if counts[color] > 0:
                break

        counts[color] -= 1
        result.append(color)
        pos = palette.index(color)

    return "".join(result)

print("Part 1:", move(input))
print("Part 2:", move(rearrange(input)))
