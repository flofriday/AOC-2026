def is_square(board, pos, size, rotate=0):
    x = pos[0]
    y = pos[1]
    off = size - 1
    return (
        board[y][x + rotate] == "#"
        and board[y + rotate][x + off] == "#"
        and board[y + off][x + off - rotate] == "#"
        and board[y + off - rotate][x] == "#"
    )


def part1(content: str, verbose=False):
    board = [[c for c in l.strip()] for l in content.splitlines()]
    width = len(board)

    num_squares = 0

    # start left corner
    for row in range(0, width - 1):
        for col in range(0, width - 1):
            if board[row][col] == ".":
                continue

            for size in range(2, min(width - col, width - row) + 1):
                if is_square(board, (col, row), size):
                    num_squares += 1

    print(num_squares)


def part2(content: str, verbose=False):
    board = [[c for c in l.strip()] for l in content.splitlines()]
    width = len(board)

    num_squares = 0

    # start left corner
    for row in range(0, width - 1):
        for col in range(0, width - 1):
            for size in range(2, min(width - col, width - row) + 1):
                for rot in range(0, size - 1):
                    if verbose:
                        print([size, rot])
                    if is_square(board, (col, row), size, rot):
                        num_squares += 1

    print(num_squares)
