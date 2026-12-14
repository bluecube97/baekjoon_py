import sys

input = sys.stdin.readline

a = input().rstrip()
b = input().rstrip()
c = input().rstrip()

print(int(a) + int(b) - int(c))
print(int(str(a) + str(b)) - int(c))

