def DFS(x):
    if len(arr) == m:
        for i in arr:
            print(i, end=' ')
        print()
        return
    else:
        for i in range(x, n + 1):
            arr.append(i)
            DFS(i+1)
            arr.pop()

if __name__ == "__main__":
    n, m = map(int, input().split())
    arr = []
    DFS(1)