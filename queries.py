N, Q = map(lambda x: int(x), input().split())
P = list(map(lambda x: int(x) - 1, input().split()))
A = [0 for _ in range(N)]

for _ in range(Q):
    query = input()
    t, l, r, c = None, None, None, None
    if query[0] == '0' or query[0] == '1':
        t, l, r, c = map(lambda x: int(x), query.split())
    else:
        t, l, r = map(lambda x: int(x), query.split())

    if t == 0:
        for i in range(l - 1, r):
            A[i] += c
    elif t == 1:
        for i in range(l - 1, r):
            A[P[i]] += c
    elif t == 2:
        s = 0
        for i in range(l - 1, r):
            s += A[i]
        print(s)
    else:
        s = 0
        for i in range(l - 1, r):
            s += A[P[i]]
        print(s)