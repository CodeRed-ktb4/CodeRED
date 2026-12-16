"""
항상 탈출되는 경우만 준다.
노드간의 연결정보가 수시로 변경된다.
-> 같은 방 제방문 가능 -> 왕복이동하는 경로 어떻게 색출?
-> 같은 방 재방문 했을때 연결정보가 다를 수 있다.
    같은방을 방문했을때 같은 노드 정보인경우를 또 갔다면?
    
함정방은 밟으면 인접 길만 반대로 변경됨
반대로 가는 길 저장 필요

다익스트라

시작룸 스택에 넣음)
    -> 스택에서 다음 이동 룸 꺼냄
        -> 골인 룸인지 확인
            -> 최소이동 횟수 업데이트
            -> continue
        -> 트랩룸인지 확인
            -> 일반룸
                -> 이동 가능한 방들 스택에 넣기
            -> 트랩룸
                -> 인접한 길 방향 바꾸기 --> 함수 구현()
                -> 이동 가능한 방들 스택에 넣기



"""
import heapq
def solution(n, start, end, roads, traps):
    answer = 0
    
    ## init

    road_dict = dict()
    for _ in range(n+1):
        road_dict[_] = [[],[]]
    ## 0: 순방향, 1: 역방향
    for P,Q,S in roads:
        road_dict[P][0].append((Q,S))
        road_dict[Q][1].append((P,S))
    
    traps.sort()
    trap_dict = dict()
    for idx, trap_room in enumerate(traps):
        trap_dict[trap_room] = idx
        
    ## 트랩 상태
    ## 0: OFF, 1: ON
    traps_bit = 1 << len(traps)
    
    INF = float("INF")
    ## rooms[room_number][trap_state] = min_cost
    rooms = [[INF] * traps_bit for _ in range(n+1)]
    rooms[start][0] = 0
    answer = INF
    ## 소모시간, 현재지점, 함정상태
    heap = list([(0, start, 0)])
    
    while heap:
        spent_time, now, traps_state = heapq.heappop(heap)
        
        ## 길 스킵
        if spent_time > rooms[now][traps_state]:
            continue
            
        if now == end :
            answer = spent_time
            break
        now_traps_state = 0
        
        ## 현재방 트랩 켜졌는지 확인
        if now in trap_dict and (traps_state & (1 << trap_dict[now])): 
            now_traps_state = 1
        
        for direction in range(2):
            ## 순방향,역방향 전부 확인
            for nexts, next_time in road_dict[now][direction]:
                next_traps_state = 0 
                new_traps_state = traps_state
                
                ## 다음방 트랩 켜졌는지 확인
                if nexts in trap_dict and (traps_state & (1 << trap_dict[nexts])):
                    next_traps_state = 1
                    
                ## 다음방 트랩 상태 업데이트
                if nexts in trap_dict:
                    new_traps_state = (traps_state ^ (1 << trap_dict[nexts]))
                    
                ## 통과 가능한 길인지 확인
                if direction == now_traps_state ^ next_traps_state:
                    arrival_time = spent_time + next_time 
                    
                    if arrival_time < rooms[nexts][new_traps_state]:
                        rooms[nexts][new_traps_state] = arrival_time
                        heapq.heappush(heap, (arrival_time, nexts, new_traps_state))

    return answer
