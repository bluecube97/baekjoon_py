import sys

input = sys.stdin.readline
n = int(input())
player_count = [0] * 26
result = ''

for _ in range(n):
    name = input()
    c = name[0]
    player_count[ord(c) - ord('a')] += 1

for idx, val in enumerate(player_count):
    if val > 4:
        result += chr(idx + ord('a'))

if result:
    print(result)
else:
    print('PREDAJA')