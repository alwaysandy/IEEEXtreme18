import math

N, Q = map(lambda x: int(x), input().split())
salaries = list(map(lambda x: int(x), input().split()))
happiness = [0 for i in range(N)]
for _ in range(Q):
    query = input()
    t, l, r, c = None, None, None, None
    if query[0] == '0' or query[0] == '1':
        t, l, r, c = map(lambda x: int(x), query.split())
    else:
        t, l, r = map(lambda x: int(x), query.split())

    if t == 0:
        for i in range(l - 1, r):
            if c > salaries[i]:
                happiness[i] += 1
            elif c < salaries[i]:
                happiness[i] -= 1
            salaries[i] = c
    elif t == 1:
        for i in range(l - 1, r):
            salaries[i] += c
            if c > 0:
                happiness[i] += 1
            elif c < 0:
                happiness[i] -= 1
    elif t == 2:
        total = 0
        for i in range(l - 1, r):
            total += salaries[i]
        gcd = math.gcd(total, N)
        print(f"{int(total / gcd)}/{int(N / gcd)}")
    else:
        total = 0
        for i in range(l - 1, r):
            total += happiness[i]
        gcd = math.gcd(total, N)
        print(f"{int(total / gcd)}/{int(N / gcd)}")

# Can this code please run??????