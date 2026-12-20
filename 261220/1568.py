import sys

input = sys.stdin.readline
n = int(input())
k = 1
time = 0

while n > 0:
    if n < k:
        k = 1
    n -= k
    k += 1
    time += 1

print(time)