"""
최대 100X100

치즈가 아닌 공기로 BFS로 돌면서 외곽 공기 별도 표시해두다가, 치즈가 있다면 그때 그 치즈만 별도 큐에 넣어놓았다가, 
BFS 다 끝나면, 치즈들 전부 하나씩 큐에서 빼면서 외곽공기 2개 이상인 치즈만 보드에 0으로 업데이트하는작업 반복

M+2,N+2 외곽 테두리 추가해서 시작하자.
"""
import sys
from collections import deque

## 12시 부터 반시계
dx = [0,-1,0,1]
dy = [1,0,-1,0]

def main():
    
    input = sys.stdin.readline
    
    N, M = map(int, input().split())
    board = list()
    board.append([0]*(M+2))
    for _ in range(N):
        board.append(list(map(int, ("0 "+input()+" 0").split())))
    board.append([0]*(M+2))
    remain = True
    turn = -1
    
    while remain:
        outbound = [[False]*(M+2) for _ in range(N+2)]
        
        def BFS(sx,sy):
            queue = deque([(sx, sy)])
            cheesese = deque()
            outbound[sy][sx] = True
            count = 0
            remain = True
            ##외부공기확인
            while queue:
                x,y = queue.popleft()
                count+=1
                for d in range(4):
                    if 0 <= x+dx[d] < M+2 and 0 <= y+dy[d] < N+2:
                        ## 외부 공기, 아직 미방문
                        if board[y+dy[d]][x+dx[d]] == 0 and not outbound[y+dy[d]][x+dx[d]]:
                            queue.append((x+dx[d], y+dy[d]))
                            outbound[y+dy[d]][x+dx[d]] = True
                        
                        ## 접촉 치즈, 아직 미방문
                        elif board[y+dy[d]][x+dx[d]] == 1 and not outbound[y+dy[d]][x+dx[d]]:
                            cheesese.append((x+dx[d], y+dy[d]))
                            outbound[y+dy[d]][x+dx[d]] = True
                        
            removed = deque()
            ## 치즈 확인
            while cheesese:
                x,y = cheesese.popleft()
                count = 0
                for d in range(4):
                    if 0 <= x+dx[d] < M+2 and 0 <= y+dy[d] < N+2:
                        if board[y+dy[d]][x+dx[d]] == 0 and outbound[y+dy[d]][x+dx[d]]: 
                            count+=1
                if count >= 2:
                    removed.append((x,y))
            ##치즈 제거        
            while removed:
                x,y = removed.popleft()
                board[y][x] = 0

            if count == (M+2)*(N+2):
                remain = False
                
            return remain
        
        remain = BFS(0,0)
        turn+=1
    print(turn)

main()
