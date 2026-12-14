inputArr = [input() for _ in range(3)]
outputIdx = 0

for idx, value in enumerate(inputArr):
    try:
        outputIdx = (3 - idx) + int(value)
    except ValueError:
        pass

if outputIdx % 15 == 0:
    print("FizzBuzz")
elif outputIdx % 3 == 0:
    print("Fizz")
elif outputIdx % 5 == 0:
    print("Buzz")
else:
    print(outputIdx)