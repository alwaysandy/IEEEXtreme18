num_inputs = int(input())
inputs = []
for i in range(num_inputs):
    inputs.append(input())

# 2 numbers that fit every range from -100 -> 100

ranges = []
for s in inputs:
    nums = s.split()
    ranges.append([int(nums[0]), int(nums[1])])

def arr_comp(a, b):
    return a[0] > b[0]
ranges = sorted(ranges, reverse=True)
min_one = -100
max_one = 100
min_two = -100
max_two = 100

two_answers = False
impossible = False
for temps in ranges:
    if temps[0] >= min_one and temps[0] <= max_one:
        min_one = temps[0]
        if temps[1] < max_one:
            max_one = temps[1]
        continue

    if temps[0] <= min_one and temps[1] >= min_one:
        if temps[1] < max_one:
            max_one = temps[1]
        continue

    if temps[0] <= max_one and temps[1] >= max_one:
        max_one = temps[1]
        if temps[0] > min_one:
            min_one = temps[0]
        continue

    if temps[0] >= min_two and temps[0] <= max_two:
        min_two = temps[0]
        if temps[1] < max_two:
            max_two = temps[1]
        continue

    if temps[0] <= min_two and temps[1] >= min_two:
        if temps[1] < max_two:
            max_two = temps[1]
        continue

    if temps[0] <= max_two and temps[1] >= max_two:
        max_two = temps[1]
        if temps[0] > min_two:
            min_two = temps[0]
        continue

    impossible = True

if impossible:
    print(-1)
elif min_two > -100:
    print(str(min_one) + " " + str(min_two))
else:
    print(min_one)

