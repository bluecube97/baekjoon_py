input_num = list(map(int, input().split()))
a = input_num[0]
b = input_num[1]
input_num = list(map(int, input().split()))
c = input_num[0]
d = input_num[1]

if a + d > b + c:
    print(b + c)
else:
    print(a + d)