from collections import deque

# BFS
def solution(begin, target, words):
    answer = 0
    
    # 종료 조건: target이 words 목록에 없는 경우
    if target not in words:
        return 0
    
    queue = deque([(begin, 0)])
    visited = set([begin])
    
    word_length = len(begin)
    
    # BFS
    while queue:
        now_word, step = queue.popleft()
        
        # 종료 조건: 현재 단어가 목표 단어와 같을 때 
        if now_word == target:
            return step
    
        # 단어 탐색
        for next_word in words:
            # 미방문 단어
            if next_word not in visited:
                diff_count = 0
                for i in range(word_length):
                    if now_word[i] != next_word[i]:
                        diff_count += 1
                        
                        if diff_count > 1:
                            break
                
                if diff_count == 1:
                    visited.add(next_word)
                    queue.append((next_word, step + 1))
            
    
    return answer