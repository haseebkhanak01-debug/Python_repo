def table(number):
    for i in range(1,11):
        n = i*number
        print(f"{number} x {i} = {n}")
user_input = int(input("Enter Your Number :"))
table(user_input)
