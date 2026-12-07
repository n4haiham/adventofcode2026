with open("trees.txt", encoding="utf-8") as file:
	matrix = [list(line.strip()) for line in file if line.strip()]

# print(matrix)
#   1234
# 1 x..x
# 2 ....
# 3 ....
# 4 x..x 
# print("Matrix dimensions:", len(matrix), "rows x", len(matrix[0]), "columns")
# total_forests = 0
# for row_index, row in enumerate(matrix):
#     for col_index, cell in enumerate(row):
#         if cell == "#":
#             for next_index in range(col_index + 1, len(row)):
#                 if row[next_index] == "#":
#                     tree_width = next_index - col_index + 1
#                     print(f"Tree at row {row_index+1}, column {col_index+1}, tree width: {tree_width}, matrix width: {len(matrix[row_index])}")
#                     print("Checking on {row_index + tree_width + 1}, {col_index + 1} and then {row_index + tree_width + 1}, {next_index + 1} (one based)")
#                     if row_index + tree_width <= len(matrix):
#                         if next_index <= len(matrix[row_index]):
#                             if matrix[row_index + tree_width - 1][col_index] == "#" and matrix[row_index + tree_width - 1][next_index] == "#":
#                                 print(f"Found 4 trees in a square starting at {row_index + 1}, {col_index + 1}, width of tree square: {tree_width}")
#                                 total_forests += 1

# print(f"Total number of forests found: {total_forests}")


# Trees rotated
#   01234
# 0 .#...    ul = row,col = 1,2
# 1 ....#    ur = ul_row + row_delta, ul_col + col_delta
# 2 .....    
# 3 #....    ll = ur_row - col_delta, ul_row + col_delta
# 4 ...#.    lr = ll_row + col_delta, ur_col - row_delta
total_rotated_forests = 0
found_rotated_forests = set()
for row_index, row in enumerate(matrix):
    for col_index, cell in enumerate(row):
        if cell == "#":
            ul_row = row_index
            ul_col = col_index
            # print(matrix[ul_row][ul_col])
            # just looking for trees at an angle
            for ur_row, row in enumerate(matrix):
                if ur_row > row_index:
                    for ur_col, cell in enumerate(row):
                        if cell == "#":
                            # print(matrix[ur_row][ur_col])
                            col_delta = ur_col - ul_col  
                            row_delta = ur_row - ul_row 
                            ll_row = ul_row + col_delta
                            ll_col = ul_col - row_delta
                            lr_row = ur_row + col_delta
                            lr_col = ur_col - row_delta

                            ll_within_matrix = (
                                0 <= ll_row < len(matrix)
                                and 0 <= ll_col < len(matrix[ll_row])
                            )
                            lr_within_matrix = (
                                0 <= lr_row < len(matrix)
                                and 0 <= lr_col < len(matrix[lr_row])
                            )

                            # if ll_within_matrix:
                            #     print(matrix[ll_row][ll_col])
                            # if lr_within_matrix:
                            #     print(matrix[lr_row][lr_col])
                                
                            if (ll_within_matrix and lr_within_matrix):
                                if (matrix[ll_row][ll_col] == "#" and matrix[lr_row][lr_col] == "#"):
                                    corners = tuple(sorted([
                                        (ul_row, ul_col),
                                        (ur_row, ur_col),
                                        (ll_row, ll_col),
                                        (lr_row, lr_col),
                                    ]))
                                    if corners not in found_rotated_forests:
                                        found_rotated_forests.add(corners)
                                        # print(f"Found 4 trees in a rotated square starting at {ul_row}, {ul_col}")
                                        total_rotated_forests += 1
                              
print(f"Total number of rotated forests found: {total_rotated_forests}")
