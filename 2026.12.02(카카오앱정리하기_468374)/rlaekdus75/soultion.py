from collections import deque

def solution(board, commands):

    # 화면 크기 구하기
    n = len(board)
    m = len(board[0])

    # 방향 벡터 설정
    directions = {
        1: (0, 1),#오른쪽
        2: (1, 0),#아래
        3: (0, -1),#왼쪽
        4: (-1, 0)#위
    }

    # 딕셔너리에 모든 앱의 좌표 저장
    apps = {}

    for r in range(n):
        for c in range(m):
            app_id = board[r][c]

            if app_id == 0:
                continue

            if app_id not in apps:
                apps[app_id] = set()

            apps[app_id].add((r, c))

    # 이동 명령 하나씩 실행
    for app_id, arrow in commands:

        dr, dc = directions[arrow]   #방향 번호를 이용해 행과 열을 얼마나 움직여야하는지 알아낸다.

        # 큐 생성 (BFS와 유사한 방식)
        q = deque([app_id]) # 처리해야 할 앱을 순서대로 담아두는 큐
        pending = {app_id} # pending은 현재 큐에서 처리를 기다리고 있는 앱의 번호를 기록하는 집합

        while q:
            current = q.popleft()
            pending.remove(current)

            # 새로운 좌표 계산
            new_positions = set()

            for r, c in apps[current]:
                nr = (r + dr) % n
                nc = (c + dc) % m

                new_positions.add((nr, nc))

            apps[current] = new_positions

            #  다른 앱과의 충돌 확인
            for other in sorted(apps):

                if other == current:
                    continue

                if other in pending:
                    continue

                if apps[current] & apps[other]:
                    q.append(other)
                    pending.add(other)

            # 앱이 화면 경계에 걸쳐 있는지 확인
            rows = []
            cols = []

            for r, c in apps[current]:
                rows.append(r)
                cols.append(c)

            size = int(len(apps[current]) ** 0.5)

            if (max(rows) - min(rows) + 1 > size
                or max(cols) - min(cols) + 1 > size):

                q.append(current)
                pending.add(current)

    # 최종 화면 만들기
    answer = [[0] * m for _ in range(n)]

    for app_id in apps:
        for r, c in apps[app_id]:
            answer[r][c] = app_id

    # 결과 반환
    return answer
