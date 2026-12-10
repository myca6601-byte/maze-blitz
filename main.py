import sys
def solve() -> None:
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    out = []
    i = 0
    nlines = len(data)
    while i < nlines and not data[i].strip():
        i += 1
    t = int(data[i]); i += 1
    for _ in range(t):
        while i < nlines and not data[i].strip():
            i += 1
        r, c = map(int, data[i].split()); i += 1
        n = r * c
        wall = bytearray(n)
        s = -1; e = -1
        for row in range(r):
            line = data[i]; i += 1
            base = row * c
            # find S/E and walls in one pass over bytes
            for col, ch in enumerate(line):
                if ch == 35:  # '#'
                    wall[base+col] = 1
                elif ch == 83:  # 'S'
                    s = base+col
                elif ch == 69:  # 'E'
                    e = base+col
        if s < 0 or e < 0:
            out.append('-1'); continue
        if s == e:
            out.append('0'); continue
        seen = bytearray(n)
        seen[s] = 1
        q = [s]
        head = 0
        append = q.append
        found = -1
        steps = 0
        while head < len(q):
            steps += 1
            end = len(q)
            while head < end:
                pos = q[head]; head += 1
                # up
                if pos >= c:
                    np = pos - c
                    if not seen[np] and not wall[np]:
                        if np == e: found = steps; break
                        seen[np] = 1; append(np)
                # down
                if pos + c < n:
                    np = pos + c
                    if not seen[np] and not wall[np]:
                        if np == e: found = steps; break
                        seen[np] = 1; append(np)
                # left: pos % c != 0
                if pos % c:
                    np = pos - 1
                    if not seen[np] and not wall[np]:
                        if np == e: found = steps; break
                        seen[np] = 1; append(np)
                # right: (pos+1) % c != 0
                if (pos + 1) % c:
                    np = pos + 1
                    if not seen[np] and not wall[np]:
                        if np == e: found = steps; break
                        seen[np] = 1; append(np)
            if found != -1:
                break
        out.append(str(found))
    sys.stdout.write('\n'.join(out) + ('\n' if out else ''))
if __name__ == '__main__':
    solve()
