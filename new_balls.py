from itertools import combinations
import math

N, K = map(lambda x: int(x), input().split())
E = list(map(lambda x: int(x), input().split()))
for i in range(len(E)):
    for j in range(len(E) - 1, i, -1):
        if E[j] % E[i] == 0:
            del(E[j])

def find_collision_points(numbers, N):
    """
    Calculate the number of unique collision points up to N for a list of numbers.

    For example, if we have numbers [2, 3, 4] and N=12:
    - 6 is counted by both 2 and 3
    - 8 is counted by 2 and 4
    - 12 is counted by 2, 3, and 4

    Args:
        numbers: List of integers
        N: Upper bound to check for collisions

    Returns:
        Number of points that would be double-counted
    """
    # Start with total points each number hits
    total_points = sum(N // num for num in numbers)

    # Subtract points where numbers collide
    collisions = 0

    # Handle pairs (subtract overlaps)
    for i, j in combinations(numbers, 2):
        lcm_ij = math.lcm(i, j)
        collisions += N // lcm_ij

    # Handle triples (add back triple overlaps)
    for i, j, k in combinations(numbers, 3):
        lcm_ijk = math.lcm(i, j, k)
        collisions -= N // lcm_ijk

    # Handle quadruples (subtract quad overlaps)
    for i, j, k, l in combinations(numbers, 4):
        lcm_ijkl = math.lcm(i, j, k, l)
        collisions += N // lcm_ijkl

    # Continue pattern for all lengths up to len(numbers)
    # Using general form of inclusion-exclusion principle
    for r in range(5, len(numbers) + 1):
        for combo in combinations(numbers, r):
            lcm_combo = math.lcm(*combo)
            if r % 2 == 1:  # Odd length combinations add
                collisions -= N // lcm_combo
            else:  # Even length combinations subtract
                collisions += N // lcm_combo

    return total_points - collisions

hits = find_collision_points(E, N)
print(hits)
# for n in E:
#     hits += math.floor(N / n)
# print(hits)