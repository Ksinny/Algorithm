# bfs
def solution(numbers, target):
    answer = 0
    bfs = [0]
    
    
    for i in numbers:
        temp = []
        
        # numbers 값 계산
        for j in bfs:
            temp.append(j + i)
            temp.append(j - i)
        bfs = temp
    
    # 계산한 값들을 bfs에 넣고, target과 같은 값이 있다면 count
    for k in bfs:
        if k == target:
            answer += 1
            
    return answer