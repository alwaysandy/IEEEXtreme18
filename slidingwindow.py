from itertools import combinations, permutations

# array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
array = [5,1,3,4]
subsets = list(permutations(array, 2))
optimal = []
# for subset in subsets:
#     if max(array) in subset and min(array) in subset:
#         optimal.append(subset)
#     print(subset)
# print(len(subsets))
# print(subsets)
print(subsets)