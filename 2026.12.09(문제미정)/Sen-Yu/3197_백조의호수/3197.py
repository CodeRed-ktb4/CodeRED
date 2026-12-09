"""
백조 2마리
치즈 업그레이드 문제

백조 위치 찾기 ->
    1.백조 만날 수 있는지 확인하기 <-> 2.호수 얼음 녹이기

1. 백조 만날 수 있는지 확인하기
    백조 한마리에서 부터 bfs 하기
    백조 만남 -> True
    백조 못만남-> False
2. 모든 호수 순회하면서 아직 확인못한 물 에서부터 BFS 돌기
        BFS
            얼음테두리 표시하기
3. 모든 호수 순회하면서 얼음 테두리 표시한 부분 물로 변경하기
     이때 녹인 얼음만 다시 재방문가능하도록 표시하기.


"""
dx = [0,-1,0,1]
dy = [1,0,-1,0]
import sys
from collections import deque
def main():
    global R,C
    global swans

    input = sys.stdin.readline

    R,C = map(int, input().split())
    lake = [list(input().strip()) for _ in range(R)]

    swans = list()

    for y in range(R):
        for x in range(C):
            if lake[y][x] == 'L':
                 swans.append((x,y))
    day = 0
    sx, sy = swans[0]
    melt_visited = [[False]*C for _ in range(R)]

    ## 1.백조 만날 수 있는지 확인하기
    def check_meet(sx, sy):

        queue = deque([(sx, sy)])
        visited = [[False]*C for _ in range(R)]
        visited[sy][sx] = True
        while queue:
            x,y = queue.popleft()

            for d in range(4):
                nx, ny = x+dx[d], y+dy[d]
                if 0 <= nx < C and 0 <= ny < R:
                    if lake[ny][nx] == 'L' and not visited[ny][nx]:
                        return True
                    elif lake[ny][nx] == '.' and not visited[ny][nx]:
                        queue.append((nx,ny))
                        visited[ny][nx] = True

        return False



    while not check_meet(sx, sy):

        ## 2. 호수 얼음 녹이기


        melt_ice = deque()
        ## 녹일 얼음 테두리 표시하기
        def sign_melt_ice(sx, sy):
            queue = deque([(sx, sy)])
            melt_visited[sy][sx] = True

            while queue:
                x,y = queue.popleft()

                for d in range(4):
                    nx, ny = x+dx[d], y+dy[d]
                    if 0 <= nx < C and 0 <= ny < R:
                        if lake[ny][nx] == 'L' and not melt_visited[ny][nx]:
                            queue.append((nx,ny))
                            melt_visited[ny][nx] = True
                        elif lake[ny][nx] == '.' and not melt_visited[ny][nx]:
                            queue.append((nx,ny))
                            melt_visited[ny][nx] = True
                        elif lake[ny][nx] == 'X' and not melt_visited[ny][nx]:
                            melt_ice.append((nx, ny))
                            melt_visited[ny][nx] = True

        ## 2. 호수 순회 얼음표시
        for y in range(R):
            for x in range(C):
                if (lake[y][x] == '.' or lake[y][x] == 'L') and not melt_visited[y][x]:
                    sign_melt_ice(x, y)

        ## 3. 얼음 녹이기
        while melt_ice:
            x, y = melt_ice.popleft()
            lake[y][x] = '.'
            melt_visited[y][x] = False
        day+=1

    print(day)

main()
