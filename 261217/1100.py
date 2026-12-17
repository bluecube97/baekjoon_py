board = ""
for _ in range(8):
    board += input()

isFirstIsWhite = True
idx = 0
cnt = 0

for _ in range(8):
    isFirstIsWhite = not isFirstIsWhite
    for _ in range(8):
        isFirstIsWhite = not isFirstIsWhite
        if isFirstIsWhite and board[idx] == "F":
            cnt += 1
        idx += 1

print(cnt)