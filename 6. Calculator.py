import os
from colorama import init, Fore, Style

# Colorama ko initialize karna
init(autoreset=True)

# 1. Alag-alag calculation functions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

# 2. Main program ka function
def calculator():
    while True:
        # Screen clear karna (Windows ke liye 'cls', Mac/Linux ke liye 'clear')
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print(Fore.CYAN + Style.BRIGHT + "="*35)
        print(Fore.CYAN + Style.BRIGHT + "   PROFESSIONAL PYTHON CALCULATOR")
        print(Fore.CYAN + Style.BRIGHT + "="*35)

        # 3. Try-Except lagana taake crash na ho
        try:
            val_1 = float(input(Fore.YELLOW + "Enter First Value: "))
            operator = input(Fore.YELLOW + "Enter Operator (+, -, *, /): ")
            val_2 = float(input(Fore.YELLOW + "Enter Second Value: "))
        except ValueError:
            print(Fore.RED + "Invalid Input! Please enter numbers only.")
            input("Press Enter to try again...")
            continue # Loop wapis shuru se chalega

        # 4. Logic check
        if operator == "+":
            result = add(val_1, val_2)
        elif operator == "-":
            result = subtract(val_1, val_2)
        elif operator == "*":
            result = multiply(val_1, val_2)
        elif operator == "/":
            result = divide(val_1, val_2)
        else:
            result = Fore.RED + "Choose Wrong Operator!"

        # Result print karna
        print(Fore.GREEN + Style.BRIGHT + f"\nResult: {result}")
        print(Fore.CYAN + "-"*35)

        # 5. Loop se bahar nikalne ka tareeqa
        que = input(Fore.MAGENTA + "Do you want to calculate more? (Yes/No): ")
        if que.lower() == "no" or que.lower() == "n":
            print(Fore.CYAN + "Closing Calculator. Goodbye!")
            break

# Program ko start karna
if __name__ == "__main__":
    calculator()