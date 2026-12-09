"""
10번이하 움직임 시도 가능 -> 재귀 사용가능
최단거리 DFS 재귀 , 붉은 구슬들어가면 현재 턴 리턴, 파란구슬 들어가면 -1 리턴


이동할때 다른 구슬 부딫힘-> 스택넣고 그 옆 구슬부터 이동시키고, 스택에 구슬이 있다면 다시 복귀


0. 보드판 정보 등록 및 각 구슬 위치 스캔 및 정보 저장
    - #: 벽, 0: 구멍, .: 공간, R,B: 공간 및 공정보




"""
dx = [0,-1,0,1]
dy = [1,0,-1,0]
import sys
from collections import deque
N = 0
M = 0
##1. 최대 10번 재귀
def DFS(board, rx, ry, bx, by, turn, d):
    
    r = ('R',rx,ry)
    b = ('B',bx,by)
    
    ## 움직일 공 큐
    ready = deque([r,b])
    ## 다움직인 공 dict
    moved = dict()
    ## 골넣은 공 큐
    goal = []
    
    while ready:
        color,x,y = ready.popleft()
        while 0 <= x+dx[d] <= M and 0 <= y+dy[d] <= N:
            ## 안 움직인 구슬과 부딪힘
            if (board[y+dy[d]][x+dx[d]] == 'R' and 'R' not in moved) or (board[y+dy[d]][x+dx[d]] == 'B' and 'B' not in moved):
               ## 현재 구슬 다시 큐에 넣고 다음 구슬 이동시키고 다시 이동시키자.
               ready.append((color,x,y))
               break
               
            ## 벽 또는 이미 완전히 이동한 구슬과 부딪힘
            elif board[y+dy[d]][x+dx[d]] == '#' or (board[y+dy[d]][x+dx[d]] == 'R' and 'R' in moved) or (board[y+dy[d]][x+dx[d]] == 'B' and 'B' in moved):
                moved[color] = (x,y)
                break
                
            ## 구멍 도달
            elif board[y+dy[d]][x+dx[d]] == 'O':
                ## 밖으로 보내기
                board[y][x] = '.'
                x, y = -1, -1
                goal.append(color)
                break
                
            ## 공간 도달
            else:
                board[y+dy[d]][x+dx[d]] = color
                board[y][x] = '.'
                y += dy[d]
                x += dx[d]
            
    
    if 'B' in goal:
        return 100
    elif 'R' in goal:
        return turn
    elif turn == 10:
        return 11
    rx, ry = moved['R']
    bx, by = moved['B']
    answer = 11
    ## 골도달 싶래2. 4방향 움직임
    for direction in range(4):
        ## 이미 이동한 방향
        if direction == d:
            continue
        answer = min(answer, DFS([row[:] for row in board],rx,ry,bx,by,turn+1,direction))
    return answer
        
def main():
    
    input = sys.stdin.readline
    
    global N
    global M 
    N, M=  map(int, input().split())
    board = [list(input().strip()) for _ in range(N)]
    
    
    for y in range(1,N-1):
        for x in range(1,M-1):
            if board[y][x] == 'R':
                rx, ry = x, y
            elif board[y][x] == 'B':
                bx, by = x, y
    
    answer = 11
    
    
    for direction in range(4):
        answer = min(answer, DFS([row[:] for row in board],rx,ry,bx,by,1,direction))
    if answer > 10:
        answer = -1
    print(answer)

    

main()
