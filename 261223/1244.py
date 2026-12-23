n = int(input())
switch = [x == '1' for x in input().split()]
stdt_count = int(input())

for _ in range(stdt_count):
    input_map = list(map(int, input().split()))
    stdt_sex = input_map[0]
    stdt_no = input_map[1]

    if stdt_sex == 1:  # 남학생
        for idx, value in enumerate(switch):
            if (idx + 1) % stdt_no == 0:
                switch[idx] = not switch[idx]
    else:  # 여학생
        change_idx = 1
        while (stdt_no - change_idx - 1) >= 0 and (stdt_no + change_idx - 1) < n:
            if switch[stdt_no - change_idx - 1] == switch[stdt_no + change_idx - 1]:
                switch[stdt_no - change_idx - 1] = not switch[stdt_no - change_idx - 1]
                switch[stdt_no + change_idx - 1] = not switch[stdt_no + change_idx - 1]
                change_idx += 1
            else:
                break

        switch[stdt_no - 1] = not switch[stdt_no - 1]

for idx, value in enumerate(switch):
    if idx % 20 == 0 and idx != 0:
        print()
    print(1 if value else 0, end=' ')