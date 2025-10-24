from itertools import permutations
N = int(input())
A_text = input()
B_text = input()
A = []
B = []

aElements = A_text.split()
bElements = B_text.split()
for i in range(1, len(aElements)):
    A.append(int(aElements[i]))

for i in range(1, len(bElements)):
    B.append(int(bElements[i]))

s = set(A).union(set(B))
A.sort()
B.sort()

to_add = []
# set(range(1, N * 2)).difference(s)
for i in range(1, N * 2):
    if i in s:
        continue
    to_add.append(i)
# The maximum value can never be on the top array and vice versa
if N * 2 == max(A) or 1 == min(B):
    print(0)

if

# if N * 2 == 4:
#     print(4)
#
# if N * 2 == 2:
#     print(2)