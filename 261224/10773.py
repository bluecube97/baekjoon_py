k = int(input())
money = []
i = 0

for _ in range(k):
    n = int(input())
    if n == 0:
        money = money[:i - 1]
        i -= 1
    else:
        money.append(n)
        i += 1

print(sum(money))