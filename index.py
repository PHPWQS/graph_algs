"""Single-Source Shortest Path (SSSP) algorithms.
Graph format: graph[a][b] = weight  (undirected graphs list each edge twice)
"""
import heapq
from collections import deque

INF = float("inf")


# ---------- 1. Dijkstra: non-negative weights, O((V + E) log V) ----------
def dijkstra(graph, source):
    dist = {v: INF for v in graph}
    prev = {v: None for v in graph}
    dist[source] = 0
    heap = [(0, source)]                      # (distance, vertex)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:                       # outdated entry, skip
            continue
        for v, w in graph[u].items():
            if d + w < dist[v]:               # found a shorter path to v
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev


# ---------- 2. Bellman-Ford: negative weights allowed, O(V * E) ----------
def bellman_ford(graph, source):
    dist = {v: INF for v in graph}
    prev = {v: None for v in graph}
    dist[source] = 0

    for _ in range(len(graph) - 1):
        changed = False
        for u in graph:
            for v, w in graph[u].items():
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
                    changed = True
        if not changed:                       # early stop
            break

    # one more pass: if anything still improves, there is a negative cycle
    for u in graph:
        for v, w in graph[u].items():
            if dist[u] + w < dist[v]:
                raise ValueError("Graph contains a negative-weight cycle")
    return dist, prev


# ---------- 3. BFS: unweighted graph (every edge costs 1), O(V + E) ----------
def bfs_sssp(graph, source):
    dist = {v: INF for v in graph}
    prev = {v: None for v in graph}
    dist[source] = 0
    queue = deque([source])

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if dist[v] == INF:
                dist[v] = dist[u] + 1
                prev[v] = u
                queue.append(v)
    return dist, prev


# ---------- Helper: rebuild the path source -> target ----------
def get_path(prev, target):
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": {"B": 5, "C": 6, "D": 18, "E": 12, "H": 3, "J": 14},
        "B": {"A": 5, "C": 2, "I": 4, "J": 8, "K": 18},
        "C": {"A": 6, "B": 2, "F": 11, "K": 10},
        "D": {"A": 18, "E": 5, "F": 14, "J": 3},
        "E": {"A": 12, "D": 5, "F": 2, "G": 7},
        "F": {"C": 11, "D": 14, "E": 2, "J": 17},
        "G": {"E": 7, "I": 14, "K": 16, "L": 2},
        "H": {"A": 3, "I": 20},
        "I": {"B": 4, "G": 14, "H": 20},
        "J": {"A": 14, "B": 8, "D": 3, "F": 17},
        "K": {"B": 18, "C": 10, "G": 16},
        "L": {"G": 2},
    }

    source = "A"
    dist, prev = dijkstra(graph, source)

    print(f"Shortest distances from {source} (Dijkstra):")
    for v in sorted(dist):
        print(f"  {source} -> {v}: {dist[v]:>3}   path: {' > '.join(get_path(prev, v))}")

    # both algorithms must give the same answer on non-negative weights
    assert dist == bellman_ford(graph, source)[0]
    print("\nBellman-Ford gives the same distances.")
    print("BFS (hop count only):", bfs_sssp(graph, source)[0])