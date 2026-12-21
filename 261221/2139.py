import sys

input = sys.stdin.readline

DAYS = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def plus_month(month):
    return sum(DAYS[:month])


def plus_year(year, month):
    if month <= 2:
        return 0
    if year % 400 == 0:
        return 1
    elif year % 100 == 0:
        return 0
    elif year % 4 == 0:
        return 1
    return 0


while True:
    date = input().strip()
    if date == '0 0 0':
        break

    day, month, year = map(int, date.split())

    total_day = 0

    total_day += int(day)
    total_day += plus_month(int(month))
    total_day += plus_year(int(year), int(month))

    print(total_day)
