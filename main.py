"""Multi-source Dijkstra over up to 32 directed road networks.

Reads the single /input/<id>.in file, writes /output/<id>.out with one
line per map: reachable node count and sum of shortest distances from
the nearest hub.
"""

import os
from heapq import heappop, heappush


def solve_map(data, pos):
    n = data[pos]
    m = data[pos + 1]
    s = data[pos + 2]
    pos += 3
    hubs = data[pos:pos + s]
    pos += s
    if m == 0:
        # No roads: only the distinct hubs themselves are reachable.
        return len(set(hubs)), 0, pos
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u = data[pos]
        v = data[pos + 1]
        w = data[pos + 2]
        pos += 3
        graph[u].append((v, w))
    dist = [-1] * n
    heap = []
    for hub in hubs:
        if dist[hub] != 0:
            dist[hub] = 0
            heappush(heap, (0, hub))
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if dist[v] < 0 or nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    reached = 0
    total = 0
    for d in dist:
        if d >= 0:
            reached += 1
            total += d
    return reached, total, pos


def main():
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = list(map(int, handle.read().split()))
    lines = []
    pos = 1
    for _ in range(data[0]):
        reached, total, pos = solve_map(data, pos)
        lines.append(f"{reached} {total}")
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
