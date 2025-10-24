N, x = map(lambda x: int(x), input().split())
A = list(map(lambda x: int(x), input().split()))
A.sort()

count = 0
piles = []
current_pile = 0
while len(A) > 0:
    piles.append([])
    piles[current_pile].append(A[-1])
    max_piece = A[-1] - x
    del(A[-1])
    i = len(A) - 1
    while True:
        if len(A) == 0:
            break
        if i == -1:
            break

        if A[i] <= max_piece:
            max_piece = A[i] - x
            piles[current_pile].append(A[i])
            A.remove(A[i])
        i -= 1
    current_pile += 1

print(len(piles))
for pile in piles:
    pile_string = " ".join(map(lambda x: str(x), pile))
    print(f"{len(pile)} {pile_string}")
