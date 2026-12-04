from pathlib import Path

input_path = Path(__file__).parent / "4.txt"
text = input_path.read_text()


def can_print(barcode, k):
    # Printer repeats k instructions, so position i gets instruction i % k
    # All known colors that fall on the same instruction must be the same
    instructions = ["?"] * k
    for i, ch in enumerate(barcode):
        if ch == "?":
            continue
        slot = i % k
        if instructions[slot] == "?":
            instructions[slot] = ch
        elif instructions[slot] != ch:
            return False
    return True


def min_instructions(barcode):
    # Just try every length starting from 1, first one that works is the answer
    for k in range(1, len(barcode) + 1):
        if can_print(barcode, k):
            return k
    return len(barcode)


def total_instructions(text):
    total = 0
    for line in text.split():
        total += min_instructions(line)
    return total


# Examples from task
assert min_instructions("rgbrgbrgbr") == 3
assert min_instructions("?rv") == 2
assert min_instructions("o??v???y") == 5
assert min_instructions("??bg?v??") == 4
assert min_instructions("??b?????") == 1
assert min_instructions("???") == 1
assert total_instructions("rgbrgbrgbr ?rv o??v???y ??bg?v?? ??b????? ???") == 16

print("Part 1:", total_instructions(text))


def giant_barcode_instructions(text):
    # Join all lines together into one long barcode and reuse part 1 logic
    barcode = "".join(text.split())
    return min_instructions(barcode)


# Example from part 2
example2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""
assert giant_barcode_instructions(example2) == 16

print("Part 2:", giant_barcode_instructions(text))
