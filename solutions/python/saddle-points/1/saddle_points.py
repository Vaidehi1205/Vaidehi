def saddle_points(matrix):
    if not matrix:
        return []

    cols = len(matrix[0])

    for row in matrix:
        if len(row) != cols:
            raise ValueError("irregular matrix")

    rows = len(matrix)

    result = []

    row_max = [max(row) for row in matrix]

    col_min = [
        min(matrix[i][j] for i in range(rows))
        for j in range(cols)
    ]

    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == row_max[i] and matrix[i][j] == col_min[j]:
                result.append({
                    "row": i + 1,
                    "column": j + 1
                })

    return result