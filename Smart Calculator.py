"""
SMART CALCULATOR by Isomiddin

Features:
- Evaluate math expressions safely (1 + 2 * 3)
- Custom commands: sqrt, square, percent
- Scientific functions: sin, cos, tan, log
- Prevents errors and invalid operations
- Clean code architecture
"""

import math


#Utility

def safe_eval(expression: str) -> float:
    """
    Safely evaluate math expressions using a restricted environment.
    Supports +, -, *, /, %, **, math functions.
    """
    allowed_functions = {
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "pi": math.pi,
        "e": math.e,
        "abs": abs
    }

    try:
        return eval(expression, {"__builtins__": None}, allowed_functions)
    except Exception:
        raise ValueError("Invalid expression.")


#Operations

def operation_square(x: float) -> float:
    return x * x


def operation_sqrt(x: float) -> float:
    if x < 0:
        raise ValueError("Cannot compute square root of negative number.")
    return math.sqrt(x)


def operation_percent(x: float, p: float) -> float:
    return x * p / 100


#Main UI

def print_menu():
    print("\n========= SMART CALCULATOR =========")
    print("1) Calculate expression (e.g., 2+3*5)")
    print("2) Square a number")
    print("3) Square root")
    print("4) Percentage")
    print("5) Scientific (sin, cos, tan, log)")
    print("6) Exit")
    print("====================================")


def main():
    print("Welcome to Smart Calculator by Isomiddin!")

    while True:
        print_menu()
        choice = input("Choose an option (1–6): ").strip()

        #Expression Evaluation
        if choice == "1":
            expr = input("Enter expression: ")
            try:
                result = safe_eval(expr)
                print("Result:", result)
            except ValueError as e:
                print("Error:", e)

        #Square
        elif choice == "2":
            num = float(input("Enter number: "))
            print("Square:", operation_square(num))

        #Square root
        elif choice == "3":
            num = float(input("Enter number: "))
            try:
                print("Square Root:", operation_sqrt(num))
            except ValueError as e:
                print("Error:", e)

        #Percentage
        elif choice == "4":
            x = float(input("Base number: "))
            p = float(input("Percentage (%): "))
            print(f"{p}% of {x} =", operation_percent(x, p))

        #Scientific
        elif choice == "5":
            expr = input("Enter scientific expression (sin(1), log(5)): ")
            try:
                result = safe_eval(expr)
                print("Result:", result)
            except ValueError:
                print("Invalid scientific expression.")

        #Exit
        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
