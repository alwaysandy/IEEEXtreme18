import math

T = int(input())
for _ in range(T):
    N = int(input())
    A = list(map(lambda x: int(x), input().split()))
    best_case = 0
    mini = min(A)
    mini_index = A.index(mini)
    if mini_index == 0:
        first_case = mini * -1 + A[mini_index + 1]
        second_case = mini + A[mini_index + 1] * -1
        if first_case > second_case:
            best_case = first_case
        else:
            best_case = second_case
    elif mini_index == len(A) - 1:
        first_case = mini * -1 + A[mini_index - 1]
        second_case = mini + A[mini_index - 1] * -1
        if first_case > second_case:
            best_case = first_case
        else:
            best_case = second_case
    else:
        left_case = abs(mini) + abs(A[mini_index - 1])
        right_case = abs(mini) + abs(A[mini_index + 1])
        best_case = left_case if left_case > right_case else right_case
    maxi = max(A)
    maxi_index = A.index(maxi)

    if maxi_index == 0:
        first_case = maxi * -1 + A[maxi_index + 1]
        second_case = maxi + A[maxi_index + 1] * -1
        if first_case > second_case and first_case > best_case:
            best_case = first_case
        if second_case > first_case and second_case > best_case:
            best_case = second_case
    elif maxi_index == len(A) - 1:
        first_case = maxi * -1 + A[maxi_index - 1]
        second_case = maxi + A[maxi_index - 1] * -1
        if first_case > second_case and first_case > best_case:
            best_case = first_case
        if second_case > first_case and second_case > best_case:
            best_case = second_case
    else:
        left_case = abs(maxi) + abs(A[maxi_index - 1])
        right_case = abs(maxi) + abs(A[maxi_index + 1])
        if left_case > best_case:
            best_case = left_case
        if right_case > best_case:
            best_case = right_case
    print(best_case)