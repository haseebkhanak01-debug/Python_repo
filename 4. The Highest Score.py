numbers = []

for i in range(5):
    num = int(input("Enter Your Number :"))
    numbers.append(num)

highest = numbers[0]

for num in numbers:
    if num > highest:
        highest = num

print("The Highest Score is :",highest)