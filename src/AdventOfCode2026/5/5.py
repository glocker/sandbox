from pathlib import Path

input_path = Path(__file__).parent / "5.txt"
text = input_path.read_text()


def parse_buttons(text):
    # "[9] [*9] [oct]" -> ["9", "*9", "oct"]
    return [part.strip("[]") for part in text.split()]


def press(value, button):
    # Takes number on screen and returns new number after pressing button
    if button == "oct":
        return int(format(value, "o"))
    elif button == "bksp":
        s = str(value)[:-1]
        if s == "":
            return 0
        return int(s)
    elif button.startswith("*"):
        a = int(button[1:])
        return value * a
    elif button.startswith("/"):
        a = int(button[1:])
        return value // a
    elif "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    else:
        # Plain digit button, like [9]
        if value == 0:
            return int(button)
        return int(str(value) + button)


def reachable_sum(text, presses=3):
    buttons = parse_buttons(text)
    current = {0}  # numbers we have on screen right now
    seen = {0}  # every number we have ever got

    for step in range(presses):
        next_level = set()
        for value in current:
            for button in buttons:
                next_level.add(press(value, button))
        current = next_level
        seen |= next_level

    return sum(seen)


# Task example
assert reachable_sum("[9] [*9] [/2] [1->9] [oct] [bksp]") == 4268

print("Part 1:", reachable_sum(text))


def reachable_sum_unlimited(text):
    buttons = parse_buttons(text)
    current = {0}
    seen = {0}

    # Keep pressing until there is nothing new to find
    while current:
        next_level = set()
        for value in current:
            for button in buttons:
                new_value = press(value, button)
                # Screen fits only 4 digits, so bigger number means button did nothing
                if new_value > 9999:
                    continue
                if new_value not in seen:
                    next_level.add(new_value)
        seen |= next_level
        current = next_level

    return sum(seen)


# Example from part 2
assert reachable_sum_unlimited("[9] [*9] [/2] [1->9] [oct] [bksp]") == 35332647

print("Part 2:", reachable_sum_unlimited(text))
