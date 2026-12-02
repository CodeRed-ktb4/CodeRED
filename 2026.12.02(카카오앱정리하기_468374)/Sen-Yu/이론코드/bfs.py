"""
BFS (너비 우선 탐색) 템플릿
- 가까운 곳부터 한 겹씩 넓혀 간다 → 간선 가중치가 모두 같으면 "최단 거리"
- 반복문(큐) 버전이 표준이다. 재귀 버전은 "한 겹(레벨)씩 재귀" 형태로만 자연스럽다.

실행: python3 bfs.py
"""
from collections import deque


# ─────────────────────────────────────────────
# 1) 그래프 BFS · 반복문 (표준, 외울 것)
# ─────────────────────────────────────────────
def bfs(graph, start, n):
    visited = [-1] * (n + 1)          # -1 = 아직 방문 안 함 (방문 체크 + 거리 기록을 한 번에)
    visited[start] = 0
    queue = deque([start])

    while queue:
        node = queue.popleft()                 # 먼저 들어온 것부터 (FIFO)
        for next in graph[node]:
            if visited[next] == -1:                # 넣을 때 방문 체크 → 같은 노드가 큐에 두 번 안 들어감
                visited[next] = visited[node] + 1
                queue.append(next)
    return visited


# ─────────────────────────────────────────────
# 2) 그래프 BFS · 재귀 (레벨 단위)
#    "지금 겹(frontier)"을 다 처리하고, "다음 겹"을 넘기며 재귀
#    재귀 깊이 = 최단 거리의 최댓값 (그래프가 길게 이어지면 깊어짐)
# ─────────────────────────────────────────────
def bfs_recursive(graph, frontier, visited):
    if not frontier:                           # 더 넓힐 곳이 없으면 끝
        return visited
    next_frontier = []
    for node in frontier:
        for next in graph[node]:
            if visited[next] == -1:
                visited[next] = visited[node] + 1
                next_frontier.append(next)
    return bfs_recursive(graph, next_frontier, visited)


# ─────────────────────────────────────────────
# 3) 격자(2차원 지도) BFS · 반복문 — 코테에서 가장 자주 나옴
#    maze: 1 = 길, 0 = 벽 / (0,0) → (R-1,C-1) 최단 칸 수, 못 가면 -1
# ─────────────────────────────────────────────
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]      # 하, 상, 우, 좌


def grid_bfs(maze):
    R, C = len(maze), len(maze[0])
    visited = [[-1] * C for _ in range(R)]
    visited[0][0] = 1                             # 시작 칸도 1칸으로 셈 (문제마다 0/1 확인!)
    queue = deque([(0, 0)])

    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and maze[nr][nc] == 1 and visited[nr][nc] == -1:
                visited[nr][nc] = visited[r][c] + 1
                queue.append((nr, nc))
    return visited[R - 1][C - 1]


if __name__ == "__main__":
    # 예제 그래프 (무방향)
    #   1 ─ 2 ─ 4
    #   │   │
    #   3   5
    #    ╲ ╱
    #     6
    n = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    d1 = bfs(graph, 1, n)
    d2 = [-1] * (n + 1); d2[1] = 0
    d2 = bfs_recursive(graph, [1], d2)
    print("반복문 BFS 거리:", d1[1:])          # [0, 1, 1, 2, 2, 2]
    print("재귀   BFS 거리:", d2[1:])
    assert d1 == d2 == [-1, 0, 1, 1, 2, 2, 2]

    maze = [
        [1, 0, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1],
        [0, 0, 0, 0, 1],
    ]
    print("격자 BFS 최단 칸 수:", grid_bfs(maze))  # 11 (프로그래머스 1844 예제)
    assert grid_bfs(maze) == 11
    print("OK")
