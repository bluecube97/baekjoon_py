import sys

input = sys.stdin.readline


def plus_month(month):
    return_value = 0
    day = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    for i in range(month):
        return_value += day[i]

    return return_value


def plus_year(year, month):
    if year % 400 == 0 and month > 2:
        return 1
    elif year % 100 == 0 and month > 2:
        return 0
    elif year % 4 == 0 and month > 2:
        return 1
    return 0


while True:
    date = input().strip()
    if date == '0 0 0':
        break

    date = date.split()

    day = date[0]
    month = date[1]
    year = date[2]

    total_day = 0

    total_day += int(day)
    total_day += plus_month(int(month))
    total_day += plus_year(int(year), int(month))

    print(total_day)
