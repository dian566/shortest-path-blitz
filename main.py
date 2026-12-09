"""Shortest Path Blitz — fastest Python 3.13 solver.

Reads one case (N M Q, M directed edges u v w, Q queries s t) and writes
one line per query: the minimum total weight from s to t, or -1.

Speed notes (the board is decided by CPU time):
- The whole input is read at once and converted with C-level
  ``map(int, data.split())``.
- Queries are grouped by source; one Dijkstra run per distinct source,
  with results cached and reused for every query from that source.
- Each Dijkstra stops as soon as every target asked from that source
  is settled — it never searches past the last target.
- Exact Python ints throughout (answers can pass 2**53), never floats.
- Standard library only: heapq.
"""

import heapq
import os
import sys

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group query indices by source; remember each query's target.
    by_src = {}
    targets = [0] * q
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        targets[i] = t
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [i]
        else:
            lst.append(i)

    ans = [-1] * q
    heappush = heapq.heappush
    heappop = heapq.heappop

    for s, qidxs in by_src.items():
        # Targets still unanswered for this source (s == t answers itself).
        pending = set()
        for i in qidxs:
            t = targets[i]
            if t == s:
                ans[i] = 0
            else:
                pending.add(t)
        if not pending:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in pending:
                pending.discard(u)
                if not pending:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

        for i in qidxs:
            t = targets[i]
            if t != s:
                dv = dist[t]
                if dv != INF:
                    ans[i] = dv

    return "\n".join(map(str, ans)) + "\n"


def main():
    in_path = None
    out_path = None
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif len(sys.argv) > 1:
        in_path = sys.argv[1]
    else:
        try:
            names = [nm for nm in os.listdir("/input") if nm.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = "/input/" + names[0]
            out_path = "/output/" + names[0][:-3] + ".out"

    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()

    text = solve(data)

    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
