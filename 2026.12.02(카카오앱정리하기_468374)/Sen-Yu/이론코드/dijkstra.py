"""
다익스트라 (가중치 있는 최단 거리) 템플릿
- 간선 가중치가 0 이상일 때만 쓴다 (음수 간선 → 벨만-포드)
- 아직 확정 안 된 노드 중 "가장 가까운 것"을 힙에서 꺼내 확정하고, 이웃 거리를 줄인다(relax)
- 반복문(힙) 버전이 표준이다. 재귀 버전은 같은 반복을 재귀로 바꾼 것일 뿐이라 실전에서는 쓰지 않는다
  (재귀 깊이 = 힙에서 꺼내는 횟수 ≈ 간선 수 → 큰 입력에서 RecursionError)

실행: python3 dijkstra.py
"""
import heapq

INF = float("inf")


# ─────────────────────────────────────────────
# 1) 다익스트라 · 반복문 (표준, 외울 것)
#    graph[a] = [(b, cost), ...]
# ─────────────────────────────────────────────
def dijkstra(graph, start, n):
    dist = [INF] * (n + 1)
    dist[start] = 0
    heap = [(0, start)]                        # (거리, 노드) — 거리가 앞이어야 거리순으로 꺼냄

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:                     # 이미 더 짧은 거리로 확정된 노드 → 낡은 기록이니 건너뛰기
            continue
        for next, cost in graph[node]:
            nd = d + cost
            if nd < dist[next]:                 # 더 짧은 길을 찾으면 갱신하고 힙에 넣기
                dist[next] = nd
                heapq.heappush(heap, (nd, next))
    return dist


# ─────────────────────────────────────────────
# 2) 다익스트라 · 재귀 (같은 동작을 재귀로 표현 — 구조 이해용)
# ─────────────────────────────────────────────
def dijkstra_recursive(graph, heap, dist):
    if not heap:
        return dist
    d, node = heapq.heappop(heap)
    if d <= dist[node]:
        for next, cost in graph[node]:
            nd = d + cost
            if nd < dist[next]:
                dist[next] = nd
                heapq.heappush(heap, (nd, next))
    return dijkstra_recursive(graph, heap, dist)


# ─────────────────────────────────────────────
# 3) 경로 복원 — 최단 거리뿐 아니라 "어떤 길로 갔는지"가 필요할 때
# ─────────────────────────────────────────────
def dijkstra_with_path(graph, start, end, n):
    dist = [INF] * (n + 1)
    prev = [0] * (n + 1)                       # prev[x] = x로 오기 직전 노드
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for next, cost in graph[node]:
            if d + cost < dist[next]:
                dist[next] = d + cost
                prev[next] = node
                heapq.heappush(heap, (d + cost, next))

    path = []
    cur = end
    while cur != start:                        # 도착점에서 거꾸로 따라가기
        path.append(cur)
        cur = prev[cur]
    path.append(start)
    return dist[end], path[::-1]


if __name__ == "__main__":
    # 예제 그래프 (방향, 가중치)
    n = 6
    edges = [(1, 2, 2), (1, 3, 5), (2, 3, 1), (2, 4, 2),
             (3, 5, 3), (4, 5, 1), (4, 6, 4), (5, 6, 1)]
    graph = [[] for _ in range(n + 1)]
    for a, b, c in edges:
        graph[a].append((b, c))                # 무방향이면 graph[b].append((a, c))도 추가

    d1 = dijkstra(graph, 1, n)
    d2 = [INF] * (n + 1); d2[1] = 0
    d2 = dijkstra_recursive(graph, [(0, 1)], d2)
    print("반복문 다익스트라:", d1[1:])         # [0, 2, 3, 4, 5, 6]
    print("재귀   다익스트라:", d2[1:])
    assert d1 == d2 and d1[1:] == [0, 2, 3, 4, 5, 6]

    cost, path = dijkstra_with_path(graph, 1, 6, n)
    print("1 → 6 최단 거리와 경로:", cost, path)  # 6 [1, 2, 4, 5, 6]
    assert (cost, path) == (6, [1, 2, 4, 5, 6])
    print("OK")
