def main():
    print("Simple Calculator")
    try:
        a = float(input("First number: "))
        op = input("Operator (+, -, *, /): ").strip()
        b = float(input("Second number: "))
        if op == "+": result = a + b
        elif op == "-": result = a - b
        elif op == "*": result = a * b
        elif op == "/" and b != 0: result = a / b
        elif op == "/": raise ZeroDivisionError("Cannot divide by zero")
        else: raise ValueError("Unknown operator")
        print("Result:", result)
    except ValueError as exc:
        print("Input error:", exc)
    except ZeroDivisionError as exc:
        print(exc)
if __name__ == "__main__": main()
