"""
board -> convert() -> dict_apps -> bfs() -> reconvert() -> board
1. board → dict_apps 변환 ([id]: 좌상단 x, y, size)
2. 명령마다 BFS로 민다
    연결큐에서 꺼낸 앱이 보드 밖으로 나가는지 확인.
3. 안 나간다면 예비이동큐에 넣고, 이동할 자리에 겹치는 앱들을 연결큐에 넣기
   나간다면 외부큐에 기록만 하고 보드에서 들어내기 (다른 앱을 막지 않음)
   BFS가 끝나면 예비이동큐 전체를 한 칸 이동
4. 외부큐에서 하나씩 꺼내서 반대편으로 넘기기
   경계에 붙은 줄부터 한 줄씩 들어오면서, 그 줄에 겹치는 앱들로 3번을 다시 진행
   (여기서 또 나가는 앱은 외부큐 뒤에 붙는다)
5. dict_apps → board 다시 그리기
"""
from collections import deque

## 방향: 1 오른쪽, 2 아래, 3 왼쪽, 4 위 (0번은 자리 맞춤용)
## y는 아래로 갈수록 커지므로 아래 = +1, 위 = -1
dx = [0,1,0,-1,0]
dy = [0,0,1,0,-1]

class app:
    def __init__(self, x, y, size):
        self.x = x          ## 좌상단 끝점 x
        self.y = y          ## 좌상단 끝점 y
        self.size = size    ## 1 <= 정사각형 크기

## 1. board에서 id별 앱 정보 뽑기
def convert(board,n,m):
    dict_apps = dict()

    for y in range(n):
        x = 0
        while x < m:
            now_id = board[y][x]
            if now_id > 0 and now_id not in dict_apps:
                ## 처음 만난 칸 = 좌상단. 오른쪽으로 같은 id가 이어지는 길이 = 크기
                size = 1
                while x+size < m and now_id == board[y][x+size]:
                    size += 1
                dict_apps[now_id] = app(x,y,size)
                x += size-1
            x += 1

    return dict_apps

## 5. dict_apps를 다시 board로 그리기
def reconvert(dict_apps,n,m):
    board = [[0] * m for _ in range(n)]

    for now_id, now_app in dict_apps.items():
        for y in range(now_app.size):
            for x in range(now_app.size):
                board[now_app.y+y][now_app.x+x] = now_id

    return board

## 두 직사각형(좌상단 x, y, 가로 w, 세로 h)이 한 칸이라도 겹치는지
def is_overlap(x1, y1, w1, h1, x2, y2, w2, h2):
    return x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1

def solution(board, commands):
    N,M = len(board), len(board[0])

    ## 1. board → dict_apps
    dict_apps = convert(board,N,M)
    outside = set()             ## 보드에서 들어낸 앱 id (겹침 검사에서 뺀다)
    out_queue = deque()         ## 외부큐: (id, 방향)

    ## 2~3. start_ids에서 시작해 같이 밀리는 앱을 BFS로 모으고, 한꺼번에 한 칸 이동
    def bfs(start_ids, direction):
        queue = deque(start_ids)            ## 연결큐
        visited = set(start_ids)
        ready = []                          ## 예비이동큐

        while queue:
            now_id = queue.popleft()
            now_app = dict_apps[now_id]
            size = now_app.size
            next_x = now_app.x + dx[direction]
            next_y = now_app.y + dy[direction]

            ## 3. 보드 밖으로 나감 → 외부큐에 기록하고 보드에서 들어낸다
            if not (0 <= next_x and next_x+size <= M and 0 <= next_y and next_y+size <= N):
                outside.add(now_id)
                out_queue.append((now_id, direction))
                continue

            ## 3. 안 나감 → 예비이동큐. 이동할 자리에 겹치는 앱들을 연결큐에
            ready.append(now_id)
            for other_id, other_app in dict_apps.items():
                if other_id in visited or other_id in outside:
                    continue
                if is_overlap(next_x, next_y, size, size,
                              other_app.x, other_app.y, other_app.size, other_app.size):
                    visited.add(other_id)
                    queue.append(other_id)

        ## 3. BFS가 끝나면 예비이동큐 전체를 한 칸 이동
        for now_id in ready:
            dict_apps[now_id].x += dx[direction]
            dict_apps[now_id].y += dy[direction]

    ## 4. 외부큐의 앱을 반대편에서 한 줄씩 들여보낸다
    def spawn():
        while out_queue:
            now_id, direction = out_queue.popleft()
            now_app = dict_apps[now_id]
            size = now_app.size

            ## 반대편 끝 위치로 좌표를 옮긴다 (아직 outside라 다른 앱을 막지 않음)
            if direction == 1:
                now_app.x = 0
            elif direction == 2:
                now_app.y = 0
            elif direction == 3:
                now_app.x = M - size
            else:
                now_app.y = N - size

            ## 경계에 붙은 줄부터 한 줄씩: 그 줄(가로 w, 세로 h)에 겹치는 앱들을 3번처럼 민다
            for step in range(size):
                if direction == 1:
                    lx, ly, w, h = now_app.x + step, now_app.y, 1, size
                elif direction == 2:
                    lx, ly, w, h = now_app.x, now_app.y + step, size, 1
                elif direction == 3:
                    lx, ly, w, h = now_app.x + size-1-step, now_app.y, 1, size
                else:
                    lx, ly, w, h = now_app.x, now_app.y + size-1-step, size, 1

                start_ids = []
                for other_id, other_app in dict_apps.items():
                    if other_id == now_id or other_id in outside:
                        continue
                    if is_overlap(lx, ly, w, h,
                                  other_app.x, other_app.y, other_app.size, other_app.size):
                        start_ids.append(other_id)
                if start_ids:
                    bfs(start_ids, direction)

            ## 다 들어왔으니 다시 보드 위의 앱
            outside.discard(now_id)

    ## 2. 명령마다: BFS로 밀고, 나간 앱을 들여보낸다
    for now_id, direction in commands:
        bfs([now_id], direction)
        spawn()

    ## 5. dict_apps → board
    answer = reconvert(dict_apps,N,M)
    return answer
