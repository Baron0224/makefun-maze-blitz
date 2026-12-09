"""64-Maze Blitz: fastest Python solver.

Reads a batch of mazes from /input/<id>.in (or argv paths for local
testing) and writes one shortest-path length per maze to /output/<id>.out.

Method: bidirectional BFS on a flat grid padded with a 1-cell wall border
(so neighbours never need bounds checks). Levels are expanded strictly
alternating sides and a node is reported as the meeting point when it is
popped while already visited by the other side -- that ordering is what
makes the first meeting the true shortest path. Queues are plain lists
with head indexes (faster than deque here). Standard library only.
"""

import os
import sys

WALL = 35  # ord('#')
S_CH = 83  # ord('S')
E_CH = 69  # ord('E')


def solve_maze(grid, W, n, s, e):
    da = [-1] * n
    db = [-1] * n
    da[s] = 0
    db[e] = 0
    qa = [s]
    qb = [e]
    ha = 0
    hb = 0
    wall = WALL
    while True:
        # One level from S side.
        end = len(qa)
        while ha < end:
            u = qa[ha]
            ha += 1
            d = db[u]
            if d >= 0:
                return da[u] + d
            du = da[u] + 1
            v = u - W
            if grid[v] != wall and da[v] < 0:
                da[v] = du
                qa.append(v)
            v = u + W
            if grid[v] != wall and da[v] < 0:
                da[v] = du
                qa.append(v)
            v = u - 1
            if grid[v] != wall and da[v] < 0:
                da[v] = du
                qa.append(v)
            v = u + 1
            if grid[v] != wall and da[v] < 0:
                da[v] = du
                qa.append(v)
        if ha >= len(qa):
            return -1
        # One level from E side.
        end = len(qb)
        while hb < end:
            u = qb[hb]
            hb += 1
            d = da[u]
            if d >= 0:
                return d + db[u]
            du = db[u] + 1
            v = u - W
            if grid[v] != wall and db[v] < 0:
                db[v] = du
                qb.append(v)
            v = u + W
            if grid[v] != wall and db[v] < 0:
                db[v] = du
                qb.append(v)
            v = u - 1
            if grid[v] != wall and db[v] < 0:
                db[v] = du
                qb.append(v)
            v = u + 1
            if grid[v] != wall and db[v] < 0:
                db[v] = du
                qb.append(v)
        if hb >= len(qb):
            return -1


def solve_all(data):
    lines = data.split(b"\n")
    i = 0
    t = int(lines[i])
    i += 1
    out = []
    for _ in range(t):
        hdr = lines[i]
        i += 1
        sp = hdr.find(b" ")
        R = int(hdr[:sp])
        C = int(hdr[sp + 1:])
        W = C + 2
        n = (R + 2) * W
        grid = bytearray(b"#" * n)
        base = W + 1
        for r in range(R):
            row = lines[i]
            i += 1
            grid[base + r * W:base + r * W + C] = row
        s = grid.find(S_CH)
        e = grid.find(E_CH)
        out.append(solve_maze(grid, W, n, s, e))
    return out


def main(argv):
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
    else:
        names = [nm for nm in os.listdir("/input") if nm.endswith(".in")]
        if not names:
            names = os.listdir("/input")
        name = names[0]
        in_path = "/input/" + name
        out_path = "/output/" + (name[:-3] + ".out" if name.endswith(".in")
                                 else name + ".out")
        os.makedirs("/output", exist_ok=True)
    with open(in_path, "rb") as f:
        data = f.read()
    ans = solve_all(data)
    out = ("\n".join(map(str, ans)) + "\n").encode()
    with open(out_path, "wb") as f:
        f.write(out)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main(sys.argv)
