"""
DFS (깊이 우선 탐색) 템플릿
- 한 방향으로 끝까지 들어갔다가 막히면 되돌아온다
- 용도: 연결 요소(섬) 개수, 경로 존재 여부, 모든 경우 탐색(백트래킹)
- 최단 거리는 보장하지 않는다 → 최단 거리는 BFS

실행: python3 dfs.py
"""
import sys

sys.setrecursionlimit(10**6)   # 재귀 DFS는 기본 한도(1000)를 넘기 쉽다. 코테에서는 항상 넣기


# ─────────────────────────────────────────────
# 1) 그래프 DFS · 재귀 (가장 짧고 외우기 쉬움)
# ─────────────────────────────────────────────
def dfs_recursive(graph, node, visited, order):
    visited[node] = True
    order.append(node)
    for next in graph[node]:
        if not visited[next]:
            dfs_recursive(graph, next, visited, order)
    return order


# ─────────────────────────────────────────────
# 2) 그래프 DFS · 반복문 (스택)
#    - 꺼낼 때 방문 체크 (재귀와 같은 순서를 만들기 쉬움)
#    - 이웃을 거꾸로 넣어야 재귀와 같은 순서 (스택은 나중에 넣은 게 먼저 나옴)
# ─────────────────────────────────────────────
def dfs_iterative(graph, start, n):
    visited = [False] * (n + 1)
    order = []
    stack = [start]

    while stack:
        node = stack.pop()                     # 나중에 들어온 것부터 (LIFO)
        if visited[node]:                      # 스택에 같은 노드가 여러 번 들어갈 수 있음 → 꺼낼 때 거르기
            continue
        visited[node] = True
        order.append(node)
        for next in reversed(graph[node]):
            if not visited[next]:
                stack.append(next)
    return order


# ─────────────────────────────────────────────
# 3) 격자 DFS — 섬(연결된 1 덩어리) 개수 세기
# ─────────────────────────────────────────────
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def count_islands_recursive(grid):
    R, C = len(grid), len(grid[0])
    visited = [[False] * C for _ in range(R)]

    def dfs(r, c):
        visited[r][c] = True
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
                dfs(nr, nc)

    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == 1 and not visited[r][c]:
                dfs(r, c)                      # 한 번 들어가면 그 섬 전체를 방문
                count += 1
    return count


def count_islands_iterative(grid):
    R, C = len(grid), len(grid[0])
    visited = [[False] * C for _ in range(R)]
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] != 1 or visited[r][c]:
                continue
            count += 1
            visited[r][c] = True               # 격자는 "넣을 때 체크"도 많이 씀 (순서가 상관없을 때)
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                for dr, dc in DIRS:
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
                        visited[nr][nc] = True
                        stack.append((nr, nc))
    return count


if __name__ == "__main__":
    # bfs.py와 같은 그래프
    n = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    for g in graph:
        g.sort()                               # 방문 순서를 정하려면 정렬 (문제에서 "번호가 작은 것부터" 등)

    rec = dfs_recursive(graph, 1, [False] * (n + 1), [])
    it = dfs_iterative(graph, 1, n)
    print("재귀   DFS 순서:", rec)               # [1, 2, 4, 5, 6, 3]
    print("반복문 DFS 순서:", it)
    assert rec == it == [1, 2, 4, 5, 6, 3]

    grid = [
        [1, 1, 0, 0, 1],
        [1, 0, 0, 1, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 1, 1, 0],
    ]
    print("섬 개수 (재귀/반복):", count_islands_recursive(grid), count_islands_iterative(grid))  # 4 4
    assert count_islands_recursive(grid) == count_islands_iterative(grid) == 4
    print("OK")
