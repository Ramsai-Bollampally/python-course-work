#optimal equilibrium point sol:
def equilibrium(arr):
    n = len(arr)
    if n == 0:
        return -1
    lsum = 0
    rsum = 0
    p = [0]*n
    s = [0]*n
    #prefix sum condition
    p[0] = arr[0]
    for i in range(1,n):
        p[i] = p[i-1]+arr[i]
    #suffix sum condition
    s[n-1] = arr[n-1]
    for i in range(n-2):
        s[i] = s[i+1]+arr[i]
    #find equilibrium
    for i in range(n):
        lsum = p[i-1] if i>0 else 0
        rsum = s[i+1] if i<n-1 else 0
        if lsum == rsum:
            return i
    return -1
arr = list(map(int, input().split()))
print(equilibrium(arr))
