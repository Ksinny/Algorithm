def DFS(x):
    if len(arr) == m:
        for i in arr:
            print(i, end=' ')
        print()
        return
    else:
        for i in range(x, len(s)):
            arr.append(s[i])
            DFS(i+1)
            arr.pop()

def sort():
    is_sorted = False
    while not is_sorted:
        is_sorted = True
        for i in range(0, len(s)-1):
            if s[i] > s[i + 1]:
                s[i], s[i+1] = s[i+1], s[i]
                is_sorted = False
            elif s[i] < s[i + 1]:
                continue


if __name__ == "__main__":
    n, m = map(int, input().split())
    s = list(map(int, input().split()))
    arr = []
    sort()
    DFS(0)