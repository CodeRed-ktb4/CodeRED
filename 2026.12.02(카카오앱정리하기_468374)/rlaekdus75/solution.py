def solution(board, commands):

    # 1. 화면 크기 구하기
    n = len(board)
    m = len(board[0])

    # 2. 방향 벡터 설정
    directions = {
        1: (0, 1),  # 오른쪽
        2: (1, 0),  # 아래
        3: (0, -1), # 왼쪽
        4: (-1, 0)  # 위
    }

    # 3. 딕셔너리에 모든 앱의 좌표 저장
    apps = {}

    for r in range(n):
        for c in range(m):
            app_id = board[r][c]

            if app_id == 0:
                continue

            if app_id not in apps:
                apps[app_id] = set()

            apps[app_id].add((r, c))

    # 4. 이동 명령 하나씩 실행
    for app_id, arrow in commands:

        dr, dc = directions[arrow]

        # 5. 스택 생성 (DFS와 유사한 방식)
        stack = [app_id]
        pending = {app_id}

        while stack:
            current = stack.pop()
            pending.remove(current)

            # 6. 새로운 좌표 계산
            new_positions = set()

            for r, c in apps[current]:

                nr = r + dr
                nc = c + dc

                # 위쪽을 벗어나는 경우
                if nr < 0:
                    nr = n - 1

                # 아래쪽을 벗어나는 경우
                if nr >= n:
                    nr = 0

                # 왼쪽을 벗어나는 경우
                if nc < 0:
                    nc = m - 1

                # 오른쪽을 벗어나는 경우
                if nc >= m:
                    nc = 0

                new_positions.add((nr, nc))

            apps[current] = new_positions

            # 7. 앱이 화면 경계에 걸쳐 있는지 확인
            rows = []
            cols = []

            for r, c in apps[current]:
                rows.append(r)
                cols.append(c)

            size = int(len(apps[current]) ** 0.5)

            if (max(rows) - min(rows) + 1 > size
                or max(cols) - min(cols) + 1 > size):

                stack.append(current)
                pending.add(current)

            # 8. 다른 앱과의 충돌 확인
            for other in sorted(apps, reverse=True):

                if other == current:
                    continue

                if other in pending:
                    continue

                if apps[current] & apps[other]:
                    stack.append(other)
                    pending.add(other)

    # 9. 최종 화면 만들기
    answer = [[0] * m for _ in range(n)]

    for app_id in apps:
        for r, c in apps[app_id]:
            answer[r][c] = app_id

    # 10. 결과 반환
    return answer
