# N, K = map(lambda x: int(x), input().split())
# # E = map(lambda x: int(x), input().split())
# E = [int(x) for x in input().split()]
# # tiles_hit = set()
#
# bits = [False] * (N+1)
# for elasticity in E:
#     # if elasticity / 2 in E and 2 in E:
#     #     continue
#     for multiple in range(elasticity, N+1, elasticity):
#         # print(multiple)
#         bits[multiple] = True
#         # print(bits[multiple])
#         # tiles_hit.append(multiple)
#     # print("----------------------------------")
# # print(len(set(tiles_hit)))
# tiles_hit = bits.count(True)
# print(tiles_hit)
N, K = [int(x) for x in input().split()]
E = [int(x) for x in input().split()]

print(type(N))
bits = [False] * (N+1)
for elasticity in E:
    current_multiple = elasticity
    while current_multiple <= N:
        bits[current_multiple] = True
        current_multiple += elasticity
print(bits.count(True))