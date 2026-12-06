import sys

def count_squares_at(grid: list[str], r: int, c: int):
    cnt = 0

    for size in range(1, min(len(grid) - r, len(grid[r]) - c)):
        if (grid[r][c] == '#' and
            grid[r + size][c] == '#' and
            grid[r][c + size] == '#' and
            grid[r + size][c + size] == '#'):
                cnt += 1

    return cnt


def count_squares_at_rot(grid: list[str], r: int, c: int):
    cnt = 0

    for size in range(1, min(len(grid) - r, len(grid[r]) - c)):
        for rot in range(size):
            if (grid[r][c + rot] == '#' and
                grid[r + size - rot][c] == '#' and
                grid[r + rot][c + size] == '#' and
                grid[r + size][c + size - rot] == '#'):
                    cnt += 1

    return cnt



def count_squares(grid: list[str], rot=False):
    cnt = 0

    for r, row in enumerate(grid):
        for c, _ in enumerate(row):
            if rot:
                cnt += count_squares_at_rot(grid, r, c)
            else:
                cnt += count_squares_at(grid, r, c)

    return cnt


grid = [line.strip() for line in sys.stdin]

print('part 1:', count_squares(grid))
print('part 2:', count_squares(grid, rot = True))

