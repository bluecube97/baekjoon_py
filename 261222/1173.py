import sys

line = input().split()
N = int(line[0])  # 운동 시간 할당량
m = int(line[1])  # 처음 맥박
M = int(line[2])  # 최대 맥박(을 초과하면 안 됨)
T = int(line[3])  # 운동 시 올라가는 맥박
R = int(line[4])  # 휴식 시 떨어지는 맥박
X = m  # 현재 맥박
time = 0

if (M - m) - T < 0:
    print(-1)
    sys.exit()

while N > 0:
    if X + T > M:
        if X - R < m:
            X = m
            time += 1
        else:
            X -= R
            time += 1
    else:
        X += T
        N -= 1
        time += 1

print(time)