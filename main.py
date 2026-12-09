"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch from /input/<id>.in (or stdin when no /input file exists) and
writes one line per maze to /output/<id>.out (or stdout): the fewest
4-directional steps from 'S' to 'E', or -1 when unreachable.

Method: bidirectional breadth-first search over a flat grid padded with
walls. One bytearray holds the state of every cell (0 unvisited, 1 reached
from S, 2 reached from E, 3 wall); one int list holds the distance from the
side that first reached each cell. Each step expands the smaller frontier by
one whole level; a level that touches the other side returns the smallest
meeting total of that level, which is the exact shortest distance.
"""

import os
import sys

_WALL = 3
_TAB = bytes(_WALL if i == 35 else 0 for i in range(256))  # '#' -> wall, else open


def solve_one(rows, r, c):
    """Shortest S->E steps in one maze given as a list of byte rows, or -1."""
    w = c + 2
    raw = b"#" * w + b"#" + b"##".join(rows) + b"#" + b"#" * w
    st = bytearray(raw.translate(_TAB))
    s = raw.find(b"S")
    e = raw.find(b"E")
    st[s] = 1
    st[e] = 2
    dist = [-1] * ((r + 2) * w)
    dist[s] = 0
    dist[e] = 0
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            na = []
            na_append = na.append
            best = -1
            for i in fa:
                j = i - 1
                v = st[j]
                if v == 0:
                    st[j] = 1
                    dist[j] = da
                    na_append(j)
                elif v == 2:
                    t = da + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i + 1
                v = st[j]
                if v == 0:
                    st[j] = 1
                    dist[j] = da
                    na_append(j)
                elif v == 2:
                    t = da + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i - w
                v = st[j]
                if v == 0:
                    st[j] = 1
                    dist[j] = da
                    na_append(j)
                elif v == 2:
                    t = da + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i + w
                v = st[j]
                if v == 0:
                    st[j] = 1
                    dist[j] = da
                    na_append(j)
                elif v == 2:
                    t = da + dist[j]
                    if best < 0 or t < best:
                        best = t
            if best >= 0:
                return best
            fa = na
        else:
            db += 1
            nb = []
            nb_append = nb.append
            best = -1
            for i in fb:
                j = i - 1
                v = st[j]
                if v == 0:
                    st[j] = 2
                    dist[j] = db
                    nb_append(j)
                elif v == 1:
                    t = db + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i + 1
                v = st[j]
                if v == 0:
                    st[j] = 2
                    dist[j] = db
                    nb_append(j)
                elif v == 1:
                    t = db + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i - w
                v = st[j]
                if v == 0:
                    st[j] = 2
                    dist[j] = db
                    nb_append(j)
                elif v == 1:
                    t = db + dist[j]
                    if best < 0 or t < best:
                        best = t
                j = i + w
                v = st[j]
                if v == 0:
                    st[j] = 2
                    dist[j] = db
                    nb_append(j)
                elif v == 1:
                    t = db + dist[j]
                    if best < 0 or t < best:
                        best = t
            if best >= 0:
                return best
            fb = nb
    return -1


def solve(data):
    toks = data.split()
    if not toks:
        return ""
    t = int(toks[0])
    out = []
    k = 1
    for _ in range(t):
        r = int(toks[k])
        c = int(toks[k + 1])
        k += 2
        out.append(str(solve_one(toks[k:k + r], r, c)))
        k += r
    return "\n".join(out) + "\n"


def main():
    # The harness mounts the input/output trees at /input and /output in its
    # container and names them in MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR; on
    # the process driver those variables hold the host directories instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
        ins = [n for n in names if n.endswith(".in")]
        if ins:
            in_path = in_dir + "/" + ins[0]
            out_path = out_dir + "/" + ins[0][:-3] + ".out"
    except OSError:
        pass
    if in_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(in_path, "rb") as f:
            data = f.read()
        res = solve(data)
        with open(out_path, "wb") as f:
            f.write(res.encode())
        # The grader reads the output as another user: make sure the file
        # itself is world-readable (never chmod the /output directory).
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
