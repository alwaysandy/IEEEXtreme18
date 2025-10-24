from itertools import permutations
import math

# We are suffering :(
inp = input().split()
num_range = int(inp[0])
prime = int(inp[1])

# perms = list(map(lambda p: list(p), list(permutations(range(1, num_range + 1)))))
ordered_counter = 0
def middle_sort(l):
    swaps = 0
    index = -1

    for j in range(len(l)):
        if l[j] == num_range:
            index = j
            break

    center_index = math.floor(len(l) / 2)
    if index == center_index:
        return l, swaps
    elif index > center_index:
        while index > center_index:
            l[index], l[index - 1] = l[index - 1], l[index]
            index -= 1
            swaps += 1
    else:
        while index < center_index:
            l[index], l[index + 1] = l[index + 1], l[index]
            index += 1
            swaps += 1

    return l, swaps

def bubbleSort(arr):
    # Traverse through first half of array elements
    swap = 0
    for i in range(math.floor(num_range / 2)):
        swapped = False

        # Last i elements are already in place
        for j in range(0, math.floor(num_range / 2) - i - 1):
            # Traverse the array from 0 to n-i-1
            # Swap if the element found is greater
            # than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap += 1
                swapped = True

            if arr[-1 - j] > arr[-2 - j]:
                arr[-1 - j], arr[-2 - j] = arr[-2 - j], arr[-1 - j]
                swap += 1
                swapped = True
        if swapped == False:
            break

    # print(np.flip(arr).tolist())
    return swap
# print(perms)
# print(middle_sort(perms[0]))
# l, swaps = middle_sort([2, 1, 5, 3, 4, 6 ,7])

all_swaps = 0
for perm in permutations(range(1, num_range + 1)):
    l, swaps = middle_sort(list(perm))
    swaps += bubbleSort(l)
    all_swaps += swaps
# print(perms)
# l, swaps = middle_sort(perms)
# swaps += (bubbleSort(l))

print(all_swaps % prime)