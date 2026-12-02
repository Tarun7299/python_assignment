
# Program 40: Validate and Complete a Sudoku Board

def validate_sudoku(board):
    digits = set("123456789")

    for i in range(9):

        row_values = [x for x in board[i] if x != "."]

        if len(row_values) != len(set(row_values)):
            return False, f"Duplicate found in row {i + 1}"

        col_values = [
            board[r][i] for r in range(9)
            if board[r][i] != "."
        ]

        if len(col_values) != len(set(col_values)):
            return False, f"Duplicate found in column {i + 1}"

    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):

            values = []

            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    if board[i][j] != ".":
                        values.append(board[i][j])

            if len(values) != len(set(values)):
                return False, "Duplicate found in a 3x3 sub-grid"

    for row in board:
        for value in row:
            if value != "." and value not in digits:
                return False, "Invalid character found"

    return True, "Board is valid"


def solve_sudoku(board):

    for row in range(9):
        for col in range(9):

            if board[row][col] == ".":

                for num in "123456789":

                    valid = True

                    for i in range(9):
                        if board[row][i] == num:
                            valid = False

                        if board[i][col] == num:
                            valid = False

                    start_row = (row // 3) * 3
                    start_col = (col // 3) * 3

                    for i in range(start_row, start_row + 3):
                        for j in range(start_col, start_col + 3):
                            if board[i][j] == num:
                                valid = False

                    if valid:
                        board[row][col] = num

                        if solve_sudoku(board):
                            return True

                        board[row][col] = "."

                return False

    return True


def print_board(board):

    for i in range(9):

        if i > 0 and i % 3 == 0:
            print("-" * 25)

        row = ""

        for j in range(9):
            row += board[i][j] + " "

            if j in [2, 5]:
                row += "| "

        print(row)


# Main program
print("Enter Sudoku board (use . for empty cells):")

board = []

for i in range(9):
    row = input(f"Enter row {i + 1} (9 characters): ").strip()
    board.append(list(row))


valid, message = validate_sudoku(board)

print("Valid Sudoku:", valid)

if not valid:
    print("Reason:", message)

elif solve_sudoku(board):
    print("Completed Sudoku:")
    print_board(board)

else:
    print("No solution exists.")
