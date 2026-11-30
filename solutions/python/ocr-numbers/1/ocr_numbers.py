def convert(input_grid):

    if len(input_grid) % 4 != 0:
        raise ValueError(
            "Number of input lines is not a multiple of four"
        )

    if len(input_grid) == 0:
        raise ValueError(
            "Number of input lines is not a multiple of four"
        )

    cols = len(input_grid[0])

    if cols % 3 != 0:
        raise ValueError(
            "Number of input columns is not a multiple of three"
        )

    if any(len(row) != cols for row in input_grid):
        raise ValueError(
            "Input lines are not all the same length"
        )

    digits = {
        (" _ ", "| |", "|_|", "   "): "0",
        ("   ", "  |", "  |", "   "): "1",
        (" _ ", " _|", "|_ ", "   "): "2",
        (" _ ", " _|", " _|", "   "): "3",
        ("   ", "|_|", "  |", "   "): "4",
        (" _ ", "|_ ", " _|", "   "): "5",
        (" _ ", "|_ ", "|_|", "   "): "6",
        (" _ ", "  |", "  |", "   "): "7",
        (" _ ", "|_|", "|_|", "   "): "8",
        (" _ ", "|_|", " _|", "   "): "9"
    }

    result = []

    for r in range(0, len(input_grid), 4):

        number = ""

        for c in range(0, cols, 3):

            cell = tuple(
                input_grid[i][c:c+3]
                for i in range(r, r+4)
            )

            number += digits.get(cell, "?")

        result.append(number)

    return ",".join(result)