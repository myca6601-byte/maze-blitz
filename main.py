"""Fast exact shortest-path solver for 64-Maze Blitz (make.fun).

Grading mode (what the grader does): the entry reads its batch from the
single file in /input/<id>.in and writes one answer line per maze to
/output/<id>.out. Standard input is closed and standard output is not read
there, so a program that only talks to stdio writes nothing and fails.
Fallback mode (the listing's public sample check): when /input holds no
.in file, read the batch from stdin and print the answers to stdout.

Algorithm: breadth-first search from S over the flat grid, level by level.
Walls are a flat bytearray (1 = '#'), built with bytes.translate so the
per-row scan runs in C; S and E are found with bytes.find. Visited is a
second bytearray. Neighbours are checked with flat-index arithmetic, no
division per cell. Deterministic, standard library only.
"""

import os
import sys

_WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))  # '#' -> 1


def shortest(walls, rows, cols, start, goal):
    """Fewest 4-directional steps from start to goal, or -1.

    Level-by-level BFS over the flat grid. ``walls`` is a flat
    bytearray (1 = '#'); ``seen`` marks visited cells.
    """
    total = rows * cols
    seen = bytearray(total)
    seen[start] = 1
    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            if cell >= cols:
                nb = cell - cols
                if not seen[nb] and not walls[nb]:
                    if nb == goal:
                        return steps
                    seen[nb] = 1
                    append(nb)
            if cell + cols < total:
                nb = cell + cols
                if not seen[nb] and not walls[nb]:
                    if nb == goal:
                        return steps
                    seen[nb] = 1
                    append(nb)
            if cell % cols:
                nb = cell - 1
                if not seen[nb] and not walls[nb]:
                    if nb == goal:
                        return steps
                    seen[nb] = 1
                    append(nb)
            if (cell + 1) % cols:
                nb = cell + 1
                if not seen[nb] and not walls[nb]:
                    if nb == goal:
                        return steps
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


def solve_all(data):
    """Parse one batch (bytes) and return the answers (bytes).

    The batch starts with T, then T mazes. Blank lines are skipped
    anywhere. A maze is "R C" followed by R rows; '.' is open, '#'
    is a wall, 'S' is the start, 'E' is the goal.
    """
    if data[:3] == b"\xef\xbb\xbf":
        data = data[3:]
    rows_in = data.splitlines()
    cursor = 0
    total_rows = len(rows_in)
    while cursor < total_rows and not rows_in[cursor].strip():
        cursor += 1
    if cursor >= total_rows:
        return b""
    cases = int(rows_in[cursor])
    cursor += 1
    answers = []
    for _ in range(cases):
        while cursor < total_rows and not rows_in[cursor].strip():
            cursor += 1
        rows, cols = (int(x) for x in rows_in[cursor].split())
        cursor += 1
        wall_bytes = []
        start = -1
        goal = -1
        for r in range(rows):
            line = rows_in[cursor]
            cursor += 1
            wall_bytes.append(line.translate(_WALL_TABLE))
            s = line.find(b"S")
            if s >= 0:
                start = r * cols + s
            e = line.find(b"E")
            if e >= 0:
                goal = r * cols + e
        if start < 0 or goal < 0:
            answers.append(b"-1")
        elif start == goal:
            answers.append(b"0")
        else:
            walls = bytearray().join(wall_bytes)
            answers.append(str(shortest(walls, rows, cols, start, goal)).encode())
    return b"\n".join(answers) + (b"\n" if answers else b"")


def main():
    in_dir = "/input"
    try:
        names = sorted(
            name for name in os.listdir(in_dir) if name.endswith(".in")
        )
    except OSError:
        names = []
    if names:
        stem = names[0]
        with open(os.path.join(in_dir, stem), "rb") as handle:
            batch = handle.read()
        answers = solve_all(batch)
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_name = stem[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as handle:
            handle.write(answers)
        return
    batch = sys.stdin.buffer.read()
    sys.stdout.buffer.write(solve_all(batch))


if __name__ == "__main__":
    main()
