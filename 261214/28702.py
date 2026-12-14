first = input()
second = input()
third = input()

inputArr = [first, second, third]
outputIdx = 0

for idx, value in enumerate(inputArr):
    try:
        int(value)
        outputIdx = (3 - idx) + int(value)
    except ValueError:
        pass

if outputIdx % 3 == 0 and outputIdx % 5 == 0:
    print("FizzBuzz")
elif outputIdx % 3 == 0 and outputIdx % 5 != 0:
    print("Fizz")
elif outputIdx % 3 != 0 and outputIdx % 5 == 0:
    print("Buzz")
else:
    print(outputIdx)