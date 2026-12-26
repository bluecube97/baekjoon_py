import sys

def calc_mbti_1v1_dist(a, b):
    result = 0
    if a[0] != b[0]:
        result += 1
    if a[1] != b[1]:
        result += 1
    if a[2] != b[2]:
        result += 1
    if a[3] != b[3]:
        result += 1

    return result

def calc_mbti_dist(a, b, c):
    result = 0
    result += calc_mbti_1v1_dist(a, b) + calc_mbti_1v1_dist(b, c) + calc_mbti_1v1_dist(a, c)

    return result

input = sys.stdin.readline
T = int(input())

for _ in range(T):
    n = int(input())
    stdt_list = list(map(str, input().split()))

    if n > 33:
        print(0)
        continue

    dist_list = []

    for i in range(0, n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                dist_list.append(calc_mbti_dist(stdt_list[i], stdt_list[j], stdt_list[k]))

    dist_list.sort()
    print(dist_list[0])