def solution(n):
    answer = []

    
    def hanoi(num, start, end, mid):    
        # 종료 조건
        if num == 1:
            answer.append([start, end])
            return;

        # num-1개 mid로 이동
        hanoi(num - 1, start, mid, end)

        # 가장 큰 원판 end로 이동
        answer.append([start, end])

        # mid의 num-1 원판들 end로 이동
        hanoi(num - 1, mid, end, start)

        
    hanoi(n, 1, 3, 2)
    
    return answer

