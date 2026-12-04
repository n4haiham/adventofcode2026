with open("trees.txt", encoding="utf-8") as file:
	matrix = [list(line.strip()) for line in file if line.strip()]

print(matrix)

print("Matrix dimensions:", len(matrix), "rows x", len(matrix[0]), "columns")
total_forests = 0
for row_index, row in enumerate(matrix):
    for col_index, cell in enumerate(row):
        if cell == "#":
            for next_index in range(col_index + 1, len(row)):
                if row[next_index] == "#":
                    tree_width = next_index - col_index + 1
                    print(f"Tree at row {row_index+1}, column {col_index+1}, tree width: {tree_width}, matrix width: {len(matrix[row_index])}")
                    print("Checking on {row_index + tree_width + 1}, {col_index + 1} and then {row_index + tree_width + 1}, {next_index + 1} (one based)")
                    if row_index + tree_width <= len(matrix):
                        if next_index <= len(matrix[row_index]):
                            if matrix[row_index + tree_width - 1][col_index] == "#" and matrix[row_index + tree_width - 1][next_index] == "#":
                                print(f"Found 4 trees in a square starting at {row_index + 1}, {col_index + 1}, width of tree square: {tree_width}")
                                total_forests += 1

print(f"Total number of forests found: {total_forests}")
#   1234
# 1 x..x
# 2 ....
# 3 ....
# 4 x..x 

# Trees rotated

total_forests = 0
for row_index, row in enumerate(matrix):
    for col_index, cell in enumerate(row):
        if cell == "#":
            for next_index in range(col_index + 1, len(row)):
                if row[next_index] == "#":
                    tree_width = next_index - col_index + 1
                    print(f"Tree at row {row_index+1}, column {col_index+1}, tree width: {tree_width}, matrix width: {len(matrix[row_index])}")
                    print("Checking on {row_index + tree_width + 1}, {col_index + 1} and then {row_index + tree_width + 1}, {next_index + 1} (one based)")
                    if row_index + tree_width <= len(matrix):
                        if next_index <= len(matrix[row_index]):
                            if matrix[row_index + tree_width - 1][col_index] == "#" and matrix[row_index + tree_width - 1][next_index] == "#":
                                print(f"Found 4 trees in a square starting at {row_index + 1}, {col_index + 1}, width of tree square: {tree_width}")
                                total_forests += 1

print(f"Total number of rotated forests found: {total_forests}")
