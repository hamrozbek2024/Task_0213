# 1-MASALA: Dijkstra (Eng qisqa yo‘l)

import heapq
import sys

input = sys.stdin.read
data = input().split()
idx = 0

n = int(data[idx]); idx += 1
m = int(data[idx]); idx += 1

g = [[] for _ in range(n + 1)]

for _ in range(m):
    u = int(data[idx]); v = int(data[idx+1]); w = int(data[idx+2])
    idx += 3
    g[u].append((v, w))
    g[v].append((u, w))

dist = [float('inf')] * (n + 1)
dist[1] = 0

pq = [(0, 1)]

while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:
        continue
    for v, w in g[u]:
        if dist[v] > d + w:
            dist[v] = d + w
            heapq.heappush(pq, (dist[v], v))

print(dist[n])
