    """
    board
    [
        [0, 2, 2, 0, 0, 0, 0, 0], 
        [0, 2, 2, 0, 0, 4, 4, 0], 
        [0, 3, 3, 3, 1, 4, 4, 0], 
        [0, 3, 3, 3, 0, 0, 0, 0], 
        [0, 3, 3, 3, 5, 5, 6, 0], 
        [0, 0, 0, 0, 5, 5, 0, 0]
    ]
    commands [ID, arrow]
    [
        [3, 1], 
        [3, 1]
    ]
    """
# 문제점 -> 뒤에 이미 옮긴 앱 2번째에서 무한루프, 타임아웃 
def solution(board, commands):
    board_dict = {} # 앱:[i,j,size]
    N = len(board)
    M = len(board[0])
    for i in range(N):
        for j in range(M):
            if board[i][j] == 0: continue
            if board[i][j] not in board_dict:
                size = 0
                for num in board[i]:
                    if num == board[i][j]: size += 1
                board_dict[board[i][j]] = [i, j, size]

    for app_id, arrow in commands:
        stack = [app_id]
        move = True                
        while stack:
            now = stack[-1]
            i, j, size = board_dict[now]

            if move:
                if arrow == 1: j += 1    # 오른쪽
                elif arrow == 2: i += 1  # 아래
                elif arrow == 3: j -= 1  # 왼쪽
                elif arrow == 4: i -= 1  # 위
                if j + size > M: j = 0
                if i + size > N: i = 0
                if j < 0: j = M - size
                if i < 0: i = N - size
                board_dict[now] = [i, j, size]

            move = False
            for dapp in board_dict:
                if dapp == now: continue
                i2, j2, size2 = board_dict[dapp]
                # 내 뒤쪽에 있는 앱은 밀지 않음 -> 피드백 
                if arrow == 1 and j2 < j: continue                  # 오른쪽으로 가는데 상대가 내 왼쪽(뒤)
                if arrow == 2 and i2 < i: continue                  # 아래로 가는데 상대가 내 위(뒤)
                if arrow == 3 and j2 + size2 > j + size: continue   # 왼쪽으로 가는데 상대가 내 오른쪽(뒤)
                if arrow == 4 and i2 + size2 > i + size: continue   # 위로 가는데 상대가 내 아래(뒤)
                if i < i2 + size2 and i2 < i + size and j < j2 + size2 and j2 < j + size:
                    stack.append(dapp)   # 겹친 앱을 스택에 넣음 -> 다음 차례에 움직임
                    move = True
                    break

            if not move:
                stack.pop()

    answer = [[0] * M for _ in range(N)]
    for app, (i, j, size) in board_dict.items():
        for di in range(size):
            for dj in range(size):
                answer[i + di][j + dj] = app
    return answer