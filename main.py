import os
from heapq import heappop, heappush


def main():
    try:
        name = os.listdir("/input")[0]
        src = "/input/" + name
        dst = "/output/" + name.rsplit(".", 1)[0] + ".out"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        name = os.listdir(here + "/input")[0]
        src = here + "/input/" + name
        os.makedirs(here + "/output", exist_ok=True)
        dst = here + "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(src, "rb") as f:
        a = list(map(int, f.read().split()))
    i = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(a[0]):
        n = a[i]; m = a[i + 1]; s = a[i + 2]; i += 3
        adj = [[] for _ in range(n)]
        # Hubs are read after building edges would need a second pass over
        # indices; remember where they are, then jump over the road lines.
        hub_at = i
        i += s
        end = i + 3 * m
        while i < end:
            adj[a[i]].append(a[i + 1] << 20 | a[i + 2])
            i += 3
        dist = [1 << 62] * n
        heap = []
        for j in range(hub_at, hub_at + s):
            h = a[j]
            dist[h] = 0
            heap.append(h)
        settled = 0
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            settled += 1
            if settled == n:
                break
            for e in adj[u]:
                nd = d + (e & 1048575)
                v = e >> 20
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, nd << 13 | v)
        cnt = 0
        total = 0
        for d in dist:
            if d != 1 << 62:
                cnt += 1
                total += d
        out.append(f"{cnt} {total}")
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")


main()
