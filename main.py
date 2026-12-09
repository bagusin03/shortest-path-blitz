"""Shortest Path Blitz: fastest exact SSSP solver (Python 3.13, stdlib only).

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
(For local testing: `python3.13 main.py <input> <output>`.)

Method: Dijkstra with a binary heap, once per distinct query source,
stopping as soon as every target of that source is settled. Queries are
grouped by source and duplicate (source, target) pairs share one answer.
Distances are exact Python ints (answers can pass 2**53); weights are
non-negative, so Dijkstra is exact, including 0-weight edges and cycles.

Speed notes (the metric is CPU time over repeated timed runs):
- Heap entries are packed into a single int, (dist << shift) | node, so
  the heap compares ints instead of tuples. shift is the bit length of
  the largest node id, so the packing is exact for any N (the rules
  bound N <= 25000, which needs 15 bits).
- A fresh [INF] * N distance list per source is allocated in C, which
  beats a timestamp array when a case has few sources.
- Input is parsed with one C-level split + int conversion; adjacency is
  built with a zip loop; self-loops are dropped (a self-loop has
  non-negative weight, so it can never improve a shortest path).
- No wall clock, no randomness: two runs write byte-identical outputs.
"""
import os
import sys
from heapq import heappush, heappop

INF = 1 << 62  # larger than any path: (N - 1) * 10**12 < 2.5 * 10**16


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_dir = "/input"
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        in_path = os.path.join(in_dir, names[0])
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    us = nums[3:3 + 3 * m:3]
    vs = nums[4:3 + 3 * m:3]
    ws = nums[5:3 + 3 * m:3]
    for u, v, w in zip(us, vs, ws):
        if u != v:
            adj[u].append((v, w))

    ans = [-1] * q
    by_src = {}
    base = 3 + 3 * m
    for qi in range(q):
        s = nums[base]
        t = nums[base + 1]
        base += 2
        if s == t:
            ans[qi] = 0
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    shift = max(1, (n - 1).bit_length())
    mask = (1 << shift) - 1
    for s, targets in by_src.items():
        if not adj[s]:
            continue  # no edge out of s: every target is unreachable
        dist = [INF] * n
        dist[s] = 0
        heap = [s]  # packed: (0 << shift) | s
        remaining = len(targets)
        push = heappush
        pop = heappop
        while heap:
            code = pop(heap)
            du = code >> shift
            u = code & mask
            if du != dist[u]:
                continue
            lst = targets.get(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            au = adj[u]
            for v, w in au:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << shift) | v)

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
