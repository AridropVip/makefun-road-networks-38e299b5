# NOTES — u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

- Bounty: 32 Road Networks: Fastest Python Shortest Paths (program/v1, fastest CPU)
- Deadline: 2026-12-20 08:00 WIB
- Judul usulan: Packed-heap multi-source Dijkstra for 32 road networks
- Repo usulan: AridropVip/makefun-road-networks-38e299b5

## Desain
- Baca satu-satunya file /input/<id>.in, tulis /output/<id>.out (fallback lokal ./input -> ./output hanya bila /input tidak ada).
- Parse int via map(int, bytes.split()); adjacency list of packed edge ints (v<<20|w, w<=10^6<2^20).
- Multi-source Dijkstra, heap key packed int (dist<<13|node, N<=5000<8192); berhenti saat semua node settled.
- Deterministik, stdlib saja (os, heapq), tanpa jaringan/secret.

## Validasi lokal (Python 3.12.3 lokal; grader 3.13)
- Contoh publik: output persis `5 11`.
- 64 map vs brute-force Bellman-Ford (termasuk M=0, self-loop, bobot 0, node tak terjangkau, edge duplikat, N=1, w=10^6): semua cocok.
- Performa simulasi /input->/output: 32 map/80.000 edge total 0,297 dtk; 1 map maks 5000 node/25.000 edge 0,126 dtk; 2 map/50.000 edge 0,319 dtk (termasuk start Python; batas 0,75 dtk, hidden test ~30-80 ribu edge).
