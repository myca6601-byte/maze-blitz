import sys
from collections import deque


def shortest(grid, rows, cols, start, goal):
    """Breadth-first search; grid is a bytearray, 1 = wall, 0 = open."""
    if start == goal:
        return 0
    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        d = dist[cell] + 1
        r, c = divmod(cell, cols)
        if r > 0:
            nxt = cell - cols
            if grid[nxt] == 0 and dist[nxt] < 0:
                if nxt == goal:
                    return d
                dist[nxt] = d
                queue.append(nxt)
        if r + 1 < rows:
            nxt = cell + cols
            if grid[nxt] == 0 and dist[nxt] < 0:
                if nxt == goal:
                    return d
                dist[nxt] = d
                queue.append(nxt)
        if c > 0:
            nxt = cell - 1
            if grid[nxt] == 0 and dist[nxt] < 0:
                if nxt == goal:
                    return d
                dist[nxt] = d
                queue.append(nxt)
        if c + 1 < cols:
            nxt = cell + 1
            if grid[nxt] == 0 and dist[nxt] < 0:
                if nxt == goal:
                    return d
                dist[nxt] = d
                queue.append(nxt)
    return -1


def main():
    lines = sys.stdin.buffer.read().splitlines()
    pos = 0
    while pos < len(lines) and not lines[pos].strip():
        pos += 1
    if pos >= len(lines):
        return
    cases = int(lines[pos])
    pos += 1
    answers = []
    for _ in range(cases):
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        rows, cols = map(int, lines[pos].split())
        pos += 1
        grid = bytearray(rows * cols)
        start = -1
        goal = -1
        for row in range(rows):
            line = lines[pos]
            pos += 1
            for col, ch in enumerate(line):
                idx = row * cols + col
                if ch == 35:
                    grid[idx] = 1
                elif ch == 83:
                    start = idx
                elif ch == 69:
                    goal = idx
        if start < 0 or goal < 0:
            answers.append("-1")
        elif start == goal:
            answers.append("0")
        else:
            answers.append(str(shortest(grid, rows, cols, start, goal)))
    sys.stdout.write("\n".join(answers) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
