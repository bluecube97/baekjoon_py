n = int(input())

for _ in range(n):
    line = input().split()
    wrong_idx = int(line[0])
    word = line[1]
    word = word[:wrong_idx - 1] + word[wrong_idx:]

    print(word)