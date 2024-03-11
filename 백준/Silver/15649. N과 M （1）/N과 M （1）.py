def DFS():
    if len(arr) == m:
        for i in arr:
            print(i, end=' ')
        print()
        return
    else:
        for i in range(1, n + 1):
            if i not in arr:
                arr.append(i)
                DFS()
                arr.pop()

if __name__ == "__main__":
    n, m = list(map(int, input().split()))
    arr = []
    DFS()