N, K = map(lambda x: int(x), input().split())
E = map(lambda x: int(x), input().split())
tiles_hit = set()
for elasticity in E:
    adder = elasticity
    while (elasticity < N):
        tiles_hit.add(elasticity)
        elasticity += adder

# Can it be this easy
print(len(tiles_hit))