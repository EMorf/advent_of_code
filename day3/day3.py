from pathlib import Path


def parse_grid(text: str) -> list[list[bool]]:
    rows = text.splitlines()
    size = len(rows)

    if size == 0:
        raise ValueError("The input grid is empty.")
    if any(len(row) != size for row in rows):
        raise ValueError("The input must have the same number of rows and columns.")

    invalid = {char for row in rows for char in row} - {".", "#"}
    if invalid:
        raise ValueError(f"Unexpected grid characters: {', '.join(sorted(invalid))}")

    return [[char == "#" for char in row] for row in rows]


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    grid = parse_grid(input_path.read_text())
    squares = 0
    size = len(grid[0])
    # Part 1
    for i, row in enumerate(grid):
        for j, col in enumerate(row):
            if not grid[i][j]:
                continue
            for d in range(1, size - max(i, j)):
                if grid[i + d][j] == grid[i][j + d] == grid[i + d][j + d] == True:
                    squares += 1
    print(squares)

    squares = 0
    # Part 2
    for i, row in enumerate(grid):
        for j, col in enumerate(row):
            if not grid[i][j]:
                continue
            for di in range(0, size):
                if di + i >= size:
                    break
                for dj in range(1, size):
                    if dj + j >= size:
                        break
                    try:
                        # top right 
                        if j - di >= 0 and i + di + dj < size and grid[i + di][j + dj] and grid[i + di + dj][j + dj - di] and grid[i + dj][j - di]:
                            squares += 1
                    except IndexError:
                        continue
        
    print(squares)
            
            
            
