"""
벨만-포드 (음수 간선이 있는 최단 거리) 템플릿
- 모든 간선을 한 바퀴 relax 하는 것을 "라운드"라고 할 때, 최대 V-1 라운드면 최단 거리가 확정된다
  (최단 경로는 같은 노드를 두 번 지나지 않으므로 간선이 많아야 V-1개)
- V번째 라운드에서도 거리가 줄어들면 → 음수 사이클이 있다 (돌수록 계속 작아짐)
- 다익스트라보다 느리다: O(V·E). 음수 간선이 있거나 음수 사이클을 판별해야 할 때만 쓴다
- 그래프를 인접 리스트가 아니라 "간선 리스트" [(a, b, cost), ...] 로 들고 다닌다

실행: python3 bellman_ford.py
"""

INF = float("inf")


# ─────────────────────────────────────────────
# 1) 벨만-포드 · 반복문 (표준, 외울 것)
#    음수 사이클이 있으면 None 반환
# ─────────────────────────────────────────────
def bellman_ford(edges, start, n):
    dist = [INF] * (n + 1)
    dist[start] = 0

    for _ in range(n - 1):                     # V-1 라운드
        updated = False
        for a, b, cost in edges:
            if dist[a] != INF and dist[a] + cost < dist[b]:   # 아직 못 간 노드(INF)에서는 출발하지 않기
                dist[b] = dist[a] + cost
                updated = True
        if not updated:                        # 한 라운드 동안 바뀐 게 없으면 더 돌아도 같다
            break

    for a, b, cost in edges:                   # V번째 확인: 아직도 줄어들면 음수 사이클
        if dist[a] != INF and dist[a] + cost < dist[b]:
            return None
    return dist


# ─────────────────────────────────────────────
# 2) 벨만-포드 · 재귀 (라운드 하나 = 재귀 한 번 — 구조 이해용)
#    처음 호출: bellman_ford_recursive(edges, dist, n - 1)
# ─────────────────────────────────────────────
def bellman_ford_recursive(edges, dist, rounds_left):
    updated = False
    for a, b, cost in edges:
        if dist[a] != INF and dist[a] + cost < dist[b]:
            dist[b] = dist[a] + cost
            updated = True
    if not updated:                            # 안 바뀌었으면 확정
        return dist
    if rounds_left == 0:                       # V번째 라운드에서도 바뀜 → 음수 사이클
        return None
    return bellman_ford_recursive(edges, dist, rounds_left - 1)


# ─────────────────────────────────────────────
# 3) 라운드별 dist 기록 (이론정리.md의 표를 확인하는 용도)
# ─────────────────────────────────────────────
def bellman_ford_rounds(edges, start, n):
    dist = [INF] * (n + 1)
    dist[start] = 0
    history = []
    for _ in range(n - 1):
        for a, b, cost in edges:
            if dist[a] != INF and dist[a] + cost < dist[b]:
                dist[b] = dist[a] + cost
        history.append(dist[1:])
    return history


if __name__ == "__main__":
    # 예제 그래프 (방향, 음수 간선 2개: 3→2(-3), 4→5(-1))
    n = 5
    edges = [(1, 2, 4), (1, 3, 2), (2, 4, 2),
             (3, 2, -3), (3, 5, 6), (4, 5, -1)]

    d1 = bellman_ford(edges, 1, n)
    d2 = [INF] * (n + 1); d2[1] = 0
    d2 = bellman_ford_recursive(edges, d2, n - 1)
    print("반복문 벨만-포드:", d1[1:])          # [0, -1, 2, 1, 0]
    print("재귀   벨만-포드:", d2[1:])
    assert d1 == d2 and d1[1:] == [0, -1, 2, 1, 0]

    rounds = bellman_ford_rounds(edges, 1, n)
    for i, r in enumerate(rounds, 1):
        print(f"  라운드 {i}:", r)
    assert rounds[0] == [0, -1, 2, 6, 5]
    assert rounds[1] == [0, -1, 2, 1, 0]
    assert rounds[2] == rounds[3] == [0, -1, 2, 1, 0]

    # 음수 사이클: 4→3(-1)을 추가하면 3→2→4→3 한 바퀴 = -3 + 2 - 1 = -2
    cyc = edges + [(4, 3, -1)]
    c2 = [INF] * (n + 1); c2[1] = 0
    print("음수 사이클 있을 때:", bellman_ford(cyc, 1, n), bellman_ford_recursive(cyc, c2, n - 1))
    assert bellman_ford(cyc, 1, n) is None
    assert bellman_ford_recursive(cyc, [0, 0] + [INF] * (n - 1), n - 1) is None

    # 시작점에서 갈 수 없는 곳의 음수 사이클은 답에 영향 없음 (dist[a] != INF 덕분)
    far = edges + [(6, 7, -5), (7, 6, -5)]
    print("못 가는 곳의 음수 사이클:", bellman_ford(far, 1, 7)[1:])
    assert bellman_ford(far, 1, 7)[1:] == [0, -1, 2, 1, 0, INF, INF]
    print("OK")
