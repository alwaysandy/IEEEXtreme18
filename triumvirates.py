import math
def approx_distance(a, b):
    # return math.sqrt((points[1][0] - points[0][0])^2 + (points[1][1] - points[0][1])^2)
    return (b[0] - a[0]) ^ 2 + (b[1] - a[1]) ^ 2


def distance(a, b):
    # return math.sqrt((points[1][0] - points[0][0])^2 + (points[1][1] - points[0][1])^2)
    return math.sqrt((b[0] - a[0]) ^ 2 + (b[1] - a[1]) ^ 2)

num_inputs = int(input())
inputs = []
for i in range(num_inputs):
    inputs.append(input())

points = []
for s in inputs:
    nums = s.split()
    points.append([int(nums[0]), int(nums[1])])
points = sorted(points)
midpoint = [(points[0][0] + points[1][0])/2,(points[0][1] + points[1][1])/2]

closest_point = None
closest_distance = None
for point in points:
    if closest_point is None:
        closest_point = point
        closest_distance = approx_distance(midpoint, point)
        continue

    dist = approx_distance(midpoint, point)
    if dist < closest_distance:
        closest_point = point
        closest_distance = dist

