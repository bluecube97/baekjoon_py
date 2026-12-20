import sys

input = sys.stdin.readline
n = int(input())
k = 1
time = 0

while n > 0:
    n -= k
    if n < 0:
        n += k
        k = 0
        time -= 1
    k += 1
    time += 1

print(time)