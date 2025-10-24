N, K = input().split()
N = list(N)
K = int(K)

swaps = 0
for j in range(0, len(N)):
    if swaps == K:
        break
    if N[j] == max(N[j:]):
        continue
    to_find = max(N[j:])
    for k in range(len(N) - 1, j, -1):
        if N[k] == to_find:
            N[j], N[k] = N[k], N[j]
            swaps += 1
            break
print(int(''.join(N)))