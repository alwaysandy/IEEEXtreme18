num_inputs = int(input())
inputs = []
for i in range(num_inputs):
    inputs.append(input())

# 2 numbers that fit every range from -100 -> 100

ranges = []
for s in inputs:
    nums = s.split()
    ranges.append([int(nums[0]), int(nums[1])])


min_one = None
min_two = None
max_one = None
max_two = None

impossible = False
for temps in ranges:
    if min_one == None:
        min_one = temps[0]
        max_one = temps[1]
        continue

    if temps[0] <= min_one:
        if temps[1] >= min_one:
            if temps[1] < max_one:
                max_one = temps[1]
            continue

    if temps[0] <= max_one:
        if temps[0] >= min_one:
            min_one = temps[0]
            if temps[1] < max_one:
                max_one = temps[1]
            continue
        if temps[1] >= min_one:
            if temps[0] > min_one:
                min_one = temps[0]
            if temps[1] < max_one:
                max_one = temps[1]
            continue

    if max_two == None:
        min_two = temps[0]
        max_two = temps[1]
        continue

    if temps[0] <= min_two:
        if temps[1] >= min_two:
            if temps[1] < max_two:
                max_two = temps[1]
            continue


    if temps[0] <= max_two:
        if temps[0] >= min_two:
            min_two = temps[0]
            if temps[1] < max_two:
                max_two = temps[1]
            continue
        if temps[1] >= min_two:
            if temps[0] > min_two:
                min_two = temps[0]
            if temps[1] < max_two:
                max_two = temps[1]
            continue

    impossible = True

if impossible:
    print(-1)
elif min_one and min_two:
    print(str(min_one) + " " + str(min_two))
else:
    print(min_one)