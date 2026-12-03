from pathlib import Path

input_path = Path(__file__).parent / "3.txt"
text = input_path.read_text()


def count_squares(text):
    rows = text.split()  # list of lines, without "\n"

    # Set of tree coordinates: {(row, col), ...}
    trees = set()
    for r, line in enumerate(rows):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))

    total = 0
    # Each tree is tried as top left corner of square
    for r, c in trees:
        size = 1
        # Grow square while bottom right corner stays inside map
        while r + size < len(rows) and c + size < len(rows[0]):
            if (
                (r, c + size) in trees            # top-right
                and (r + size, c) in trees        # bottom-left
                and (r + size, c + size) in trees  # bottom-right
            ):
                total += 1
            size += 1

    return total


# Examples from example
assert count_squares("#...# ..... ..... ..... #...#") == 1
assert count_squares(".#..# ..... ..... .#..# .....") == 1
assert count_squares("..... ..... .##.. .##.. .....") == 1
assert count_squares("#.### .##.# ##.## .#.#. .##.#") == 1
assert count_squares("#..# .##. .##. #..#") == 2
assert count_squares("#...# ..... ..#.# ..... #.#.#") == 2
assert count_squares("#...#.. ....... ..#...# ....... #...#.. ....... ..#...#") == 2
assert count_squares(".##.. .##.# ..... #.##. ..##.") == 2
assert count_squares("#.#.# ..... #.#.# ..... #.#.#") == 5
assert count_squares("##### ##### ##### ##### #####") == 30

print("Part 1:", count_squares(text))


def parse_trees(text):
    trees = set()
    for r, line in enumerate(text.split()):
        for c, ch in enumerate(line):
            if ch == "#":
                trees.add((r, c))
    return trees


def count_rotated_squares(text):
    trees = parse_trees(text)

    found = 0
    # Take every pair of trees as one SIDE of square: A -> B
    for ar, ac in trees:
        for br, bc in trees:
            if (ar, ac) == (br, bc):
                continue

            # Side vector A -> B
            dr = br - ar
            dc = bc - ac

            # Rotate it by 90 degrees: (dr, dc) -> (dc, -dr)
            # and shift both points by it to get other two corners
            c_corner = (br + dc, bc - dr)
            d_corner = (ar + dc, ac - dr)

            if c_corner in trees and d_corner in trees:
                found += 1

    # Every square was found 4 times: once from each of its 4 sides
    return found // 4


# Examples from part 2
assert count_rotated_squares("#...# ..... ..... ..... #...#") == 1
assert count_rotated_squares(".#... ....# ..... #.... ...#.") == 1
assert count_rotated_squares("..#.. ..... #...# ..... ..#..") == 1
assert count_rotated_squares("....#.. ....... #...... ....... ......# ....... ..#....") == 1
assert count_rotated_squares("#..#..# ....... ....... #..#..# ....... ....... #..#..#") == 6
assert count_rotated_squares("..#.... ....#.. .#....# ...#... #....#. ..#.... ....#..") == 6
assert count_rotated_squares("#.### .##.# ##.## .#.#. .##.#") == 5
assert count_rotated_squares("####### ####### ####### ####### ####### ####### #######") == 196

print("Part 2:", count_rotated_squares(text))
