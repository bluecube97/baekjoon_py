n = int(input())
player_list = []
result = ''

for _ in range(ord('z') - ord('a') + 1):
    player_list.append(0)

for _ in range(n):
    name = input()
    c = name[0]
    player_list[ord(c) - ord('a')] += 1

for idx, val in enumerate(player_list):
    if val > 4:
        result += chr(idx + ord('a'))

if result != '':
    print(result)
else:
    print('PREDAJA')