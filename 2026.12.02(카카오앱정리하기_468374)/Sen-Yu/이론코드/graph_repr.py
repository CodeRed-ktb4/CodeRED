"""
그래프 표현 두 가지: 인접 리스트 vs 인접 행렬
- 인접 리스트: graph[a] = a와 연결된 노드들. 메모리 O(V + E). 거의 모든 문제의 기본
- 인접 행렬:   matrix[a][b] = a-b 연결 여부(또는 비용). 메모리 O(V^2). 노드가 수백 개 이하일 때만

실행: python3 graph_repr.py
"""
from collections import deque

INF = float("inf")


# ─────────────────────────────────────────────
# 1) 만들기
# ─────────────────────────────────────────────
def build_list(edges, n):
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)                     # 무방향일 때만
    return graph


def build_matrix(edges, n):
    matrix = [[0] * (n + 1) for _ in range(n + 1)]
    for a, b in edges:
        matrix[a][b] = 1
        matrix[b][a] = 1                       # 무방향일 때만
    return matrix


def build_weighted_matrix(edges, n):
    matrix = [[INF] * (n + 1) for _ in range(n + 1)]   # 간선 없음 = INF (0이 아님!)
    for i in range(1, n + 1):
        matrix[i][i] = 0
    for a, b, cost in edges:
        matrix[a][b] = min(matrix[a][b], cost)          # 같은 간선이 여러 번 오면 가장 싼 것만
    return matrix


# ─────────────────────────────────────────────
# 2) 같은 BFS를 두 표현으로
#    리스트: 이웃만 훑음 → O(V + E)
#    행렬:   매번 1..n 전부 확인 → O(V^2)
# ─────────────────────────────────────────────
def bfs_list(graph, start, n):
    visited = [-1] * (n + 1)
    visited[start] = 0
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for next in graph[node]:
            if visited[next] == -1:
                visited[next] = visited[node] + 1
                queue.append(next)
    return visited


def bfs_matrix(matrix, start, n):
    visited = [-1] * (n + 1)
    visited[start] = 0
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for next in range(1, n + 1):            # 연결 안 된 칸까지 전부 봐야 한다
            if matrix[node][next] and visited[next] == -1:
                visited[next] = visited[node] + 1
                queue.append(next)
    return visited


if __name__ == "__main__":
    n = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]
    graph = build_list(edges, n)
    matrix = build_matrix(edges, n)

    print("인접 리스트")
    for i in range(1, n + 1):
        print(f"  graph[{i}] = {graph[i]}")
    print("인접 행렬")
    print("     " + " ".join(str(j) for j in range(1, n + 1)))
    for i in range(1, n + 1):
        print(f"  {i}: " + " ".join(str(matrix[i][j]) for j in range(1, n + 1)))

    # 이웃 찾기 / 연결 확인
    print("2의 이웃 (리스트):", graph[2])
    print("2의 이웃 (행렬)  :", [j for j in range(1, n + 1) if matrix[2][j]])
    print("2-5 연결? 리스트:", 5 in graph[2], "/ 행렬:", matrix[2][5] == 1)
    assert sorted(graph[2]) == [j for j in range(1, n + 1) if matrix[2][j]] == [1, 4, 5]

    # 두 표현의 BFS 결과는 같다
    print("BFS (리스트):", bfs_list(graph, 1, n)[1:])
    print("BFS (행렬)  :", bfs_matrix(matrix, 1, n)[1:])
    assert bfs_list(graph, 1, n) == bfs_matrix(matrix, 1, n)

    # 가중치 행렬: 없는 간선은 INF, 중복 간선은 최솟값
    wm = build_weighted_matrix([(1, 2, 7), (1, 2, 3), (2, 3, 1)], 3)
    print("가중치 행렬:", [row[1:] for row in wm[1:]])
    assert wm[1][2] == 3 and wm[1][3] == INF and wm[2][2] == 0
    print("OK")
