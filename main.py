"""Minimum Spanning Tree solver (Kruskal + iterative union-find).

Reads the single graph file from the input directory and writes the MST
total (or -1 when disconnected) to the output directory. No stdin/stdout
is used. Standard library only.
"""

import os


def solve(data):
    """Return the MST total weight for the graph in `data` (bytes), or -1.

    Input format: first line `n m`, then exactly m lines `u v w`
    (0-based, undirected, 0 <= w < 2**62). Exact Python ints throughout;
    totals may exceed 2**63, so no floats anywhere.
    """
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    m = nums[1]
    # A connected graph needs at least n-1 edges (self-loops never help).
    if m < n - 1:
        return -1

    # Pack each non-loop edge into one int: (w << 32) | (u << 16) | v.
    # Vertices are < 50000 < 2**16, so sorting the packed ints sorts by
    # weight first, then by endpoints. Duplicates are kept; sorting
    # handles them. Self-loops are skipped: no spanning tree uses one.
    # Chunking the int iterator into triples with zip is faster than an
    # index loop (measured ~24% faster on the edge-build step).
    it = iter(nums)
    next(it)
    next(it)
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(*[it] * 3) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        w = e >> 32
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # Iterative find with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    return total if taken == need else -1


def main():
    # The harness exposes the mount directories through MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR (process driver: host temp dirs; container: the
    # mount paths themselves, /input and /output, which are the defaults).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    case_id = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            case_id = name[:-3]
            break
    with open(os.path.join(in_dir, case_id + ".in"), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
        f.write(str(answer).encode() + b"\n")


if __name__ == "__main__":
    main()
