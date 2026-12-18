from pathlib import Path
with open(Path(__file__).parent / "inputs" / "day4.txt") as file:
    string = file.read()

count = 0
grid = [list(_) for _ in string.strip().split('\n')]
rows = len(grid)
cols = len(grid[0])
while True:
    to_remove = []
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '@':
                neighbor= 0
                for c in [-1,0,1]:
                    for a in [-1,0,1]:
                        if c == 0 and a == 0:
                            continue
                        nr = i + c
                        nc = j + a
                        if 0 <= nr < rows and 0 <= nc < cols:
                            if grid[nr][nc] == '@':
                                neighbor += 1
                if neighbor < 4:
                    to_remove.append((i, j))
    if len(to_remove) == 0:
        break
    count += len(to_remove)
    for r, c in to_remove:
        grid[r][c] = '.'
print(count)